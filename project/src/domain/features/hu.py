import cv2
import numpy as np
from src.domain.standard_image import image_crop_foreground, l2_normalize, validate_image


def calculate_hu_moments(image):
    """
    Tính Hu Moments dựa trên contour lớn nhất của foreground mask.

    Lưu ý: feature này nhạy với pose và crop.
    Chỉ hữu ích khi ảnh đã được căn chỉnh tốt.
    Nên đặt weight = 0 trong DEFAULT_WEIGHTS nếu kết quả không ổn định.
    """
    validate_image(image)
    image = image_crop_foreground(image)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Threshold để lấy binary mask từ grayscale
    # (nền trắng = 255, foreground < 255)
    _, binary = cv2.threshold(gray, 250, 255, cv2.THRESH_BINARY_INV)

    # Lấy contour lớn nhất → loại nhiễu nhỏ
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        largest = max(contours, key=cv2.contourArea)
        mask = np.zeros_like(binary)
        cv2.drawContours(mask, [largest], -1, 255, thickness=cv2.FILLED)
    else:
        mask = binary

    moments    = cv2.moments(mask)
    hu_moments = cv2.HuMoments(moments).flatten()
    hu_moments = -np.sign(hu_moments) * np.log10(np.abs(hu_moments) + 1e-10)

    return l2_normalize(hu_moments).astype(np.float32)
