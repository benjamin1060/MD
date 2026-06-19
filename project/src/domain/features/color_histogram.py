import cv2
import numpy as np
from src.domain.standard_image import foreground_mask_hsv, l2_normalize, validate_image


def calculate_color_histogram(image, bins=(8, 4, 4)):
    """
    Tính toán histogram màu của một hình ảnh với phân vùng 4

    Args:
        image (np.ndarray): ảnh đầu vào (BGR)
        bins (tuple): kích thước của histogram cho mỗi kênh (H, S, V)

    Returns:
        np.ndarray: chuẩn hóa histogram feature vector (float32)
    """

    validate_image(image)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    mask = foreground_mask_hsv(image).astype(np.uint8) * 255

    hist = cv2.calcHist(
        [hsv],                    # Hình ảnh HSV
        [0, 1, 2],                # Chỉ số kênh
        mask,                     # Bỏ ảnh hưởng nền/padding trắng
        bins,                     # Số lượng bins
        [0, 180, 0, 256, 0, 256]  # Miền giá trị
    )

    hist = hist.flatten()
    hist = l2_normalize(hist)

    return hist.astype(np.float32)

def calculate_spatial_color_histogram(image, bins=(8, 4, 4), grid=(2, 2)):
    """
    Tính toán histogram màu không gian của một hình ảnh với phân vùng 4

    Args:
        image (np.ndarray): ảnh đầu vào (BGR)
        bins (tuple): kích thước của histogram cho mỗi kênh (H, S, V)
        grid (tuple): kích thước của lưới phân vùng (hàng, cột)
    Returns:
        np.ndarray: chuẩn hóa histogram feature vector (float32)
    """

    validate_image(image)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    fg_mask = foreground_mask_hsv(image).astype(np.uint8) * 255
    h, w = image.shape[:2]
    gx, gy = grid
    features = []

    y_splits = np.linspace(0, h, gy + 1, dtype=int)
    x_splits = np.linspace(0, w, gx + 1, dtype=int)

    for i in range(gy):
        for j in range(gx):
            roi = hsv[y_splits[i]:y_splits[i+1], x_splits[j]:x_splits[j+1]]
            roi_mask = fg_mask[y_splits[i]:y_splits[i+1], x_splits[j]:x_splits[j+1]]

            hist = cv2.calcHist(
                [roi],
                [0,1,2],
                roi_mask,
                bins,
                [0,180, 0,256, 0,256]
            )

            hist = hist.flatten()
            features.extend(hist)

    features = np.array(features, dtype=np.float32)
    features = l2_normalize(features)

    return features