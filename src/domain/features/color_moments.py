import cv2
import numpy as np
from src.domain.standard_image import foreground_mask_hsv, l2_normalize, validate_image

def calculate_color_moments(image):
    """
    Tính toán các moment màu của một hình ảnh

    Args:
        image (np.ndarray): ảnh đầu vào (BGR)

    Returns:
        np.ndarray: vector feature chứa các moment màu (float32)
    """

    validate_image(image)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    fg_mask = foreground_mask_hsv(image)

    moments = []
    for i in range(3):  # Duyệt qua các kênh H, S, V
        channel = hsv[:, :, i].astype(np.float32)
        pixels = channel[fg_mask]
        if pixels.size == 0:
            pixels = channel.ravel()

        mean = np.mean(pixels)
        stddev = np.std(pixels)
        skewness = np.cbrt(np.mean((pixels - mean) ** 3))
        moments.extend([mean, stddev, skewness])

    feature = np.array(moments, dtype=np.float32)
    feature = l2_normalize(feature)

    return feature