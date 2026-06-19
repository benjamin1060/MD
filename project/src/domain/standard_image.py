import cv2
import numpy as np

try:
    from rembg import remove, new_session
    REMBG_AVAILABLE = True
    _REMBG_SESSION = None
except ImportError:
    REMBG_AVAILABLE = False
    _REMBG_SESSION = None


def _get_rembg_session():
    global _REMBG_SESSION
    if _REMBG_SESSION is None and REMBG_AVAILABLE:
        _REMBG_SESSION = new_session("u2net")
    return _REMBG_SESSION


def validate_image(image):
    if image is None:
        raise ValueError("Không có ảnh đầu vào")


def _composite_alpha_to_white(image):
    """
    Nếu ảnh có alpha channel (BGRA), composite lên nền trắng và trả về BGR.
    Nếu không có alpha, trả về nguyên bản.
    """
    if image is None:
        return image
    if image.ndim == 3 and image.shape[2] == 4:
        bgr   = image[:, :, :3].astype(np.float32)
        alpha = (image[:, :, 3] / 255.0)[:, :, np.newaxis]
        white = np.full_like(bgr, 255.0)
        result = (bgr * alpha + white * (1.0 - alpha))
        return np.clip(result, 0, 255).astype(np.uint8)
    return image


def remove_background_rembg(image): # tách nền
    """
    Loại bỏ nền bằng rembg và trả về ảnh BGR đã composite lên nền trắng.
    Dùng cho ảnh query để đồng nhất với pipeline notebook.
    """
    validate_image(image)

    if not REMBG_AVAILABLE:
        return image

    session = _get_rembg_session()
    if session is None:
        return image

    try:
        ok, buffer = cv2.imencode(".png", image)
        if not ok:
            return image

        output_bytes = remove(
            buffer.tobytes(),
            session=session,
            alpha_matting=True,
            alpha_matting_foreground_threshold=240,
            alpha_matting_background_threshold=10,
            alpha_matting_erode_size=10,
        )

        decoded = cv2.imdecode(np.frombuffer(output_bytes, np.uint8), cv2.IMREAD_UNCHANGED)
        if decoded is None:
            return image

        return _composite_alpha_to_white(decoded)
    except Exception:
        return image

# thêm nền trắng
def foreground_mask_hsv(image, s_thresh=25, v_thresh=245): 
    """
    Tạo foreground mask bằng cách loại nền trắng/xám nhạt.
    Giả định ảnh đã được composite lên nền trắng.
    """
    validate_image(image)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    bg_mask = (hsv[:, :, 1] < s_thresh) & (hsv[:, :, 2] > v_thresh)
    return ~bg_mask

# cắt bỏ phần thừa
def image_crop_foreground(image, s_thresh=25, v_thresh=245): 
    validate_image(image)
    fg_mask = foreground_mask_hsv(image, s_thresh=s_thresh, v_thresh=v_thresh)
    coords = np.argwhere(fg_mask)
    if coords.size == 0:
        return image
    y0, x0 = coords.min(axis=0)
    y1, x1 = coords.max(axis=0)
    return image[y0:y1 + 1, x0:x1 + 1]

# reszie bằng paddings
def resize_with_padding(image, target_size=(64, 128)):
    validate_image(image)
    h, w = image.shape[:2]
    target_w, target_h = target_size

    scale = min(target_w / w, target_h / h)
    new_w = int(w * scale)
    new_h = int(h * scale)

    resized_image = cv2.resize(image, (new_w, new_h))

    padded_image = np.full((target_h, target_w, 3), 255, dtype=np.uint8)
    pad_x = (target_w - new_w) // 2
    pad_y = (target_h - new_h) // 2
    padded_image[pad_y:pad_y + new_h, pad_x:pad_x + new_w] = resized_image

    return padded_image


def l2_normalize(vector, eps=1e-8):
    norm = np.linalg.norm(vector)
    return vector / (norm + eps)


def standardize_image(image, target_size=(224, 224)):
    """
    Chuẩn hóa ảnh đầu vào cho cả 2 trường hợp:
    - Ảnh từ DB: PNG 4 kênh (đã qua rembg trong notebook) → composite trước
    - Query image: BGR thông thường từ camera/upload

    KHÔNG chạy rembg realtime — quá chậm và không nhất quán với ảnh DB.
    """
    validate_image(image)

    # Bước 1: Nếu ảnh chưa có alpha (query/upload), chạy rembg để tách nền
    # Ảnh DB từ notebook thường đã có alpha, nên sẽ đi theo nhánh composite phía dưới.
    if not (image.ndim == 3 and image.shape[2] == 4):
        image = remove_background_rembg(image)

    # Bước 2: Composite alpha lên nền trắng (nếu có)
    image = _composite_alpha_to_white(image)

    # Bước 3: Crop vùng foreground
    cropped = image_crop_foreground(image)

    # Bước 4: Resize với padding trắng
    standardized = resize_with_padding(cropped, target_size)

    return standardized
