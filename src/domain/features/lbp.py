import cv2
import numpy as np
from skimage.feature import local_binary_pattern
from src.domain.standard_image import image_crop_foreground, l2_normalize, validate_image

def calculate_lbp_histogram(image, radius=1, n_points=8):
    """
    Tính toán histogram LBP (Local Binary Patterns) cho một hình ảnh đầu vào.

    Args:
        image (numpy.ndarray): Hình ảnh đầu vào (BGR).
        radius (int): Bán kính để tính toán LBP.
        n_points (int): Số điểm lân cận để tính toán LBP.

    Returns:
        np.ndarray: Vector đặc trưng LBP đã được chuẩn hóa (float32).
    """

    validate_image(image)
    image = image_crop_foreground(image)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Dùng uniform LBP — rotation robust, ít noise hơn default
    lbp = local_binary_pattern(gray, n_points, radius, method='uniform')
    n_bins = n_points + 2
    hist, _ = np.histogram(lbp.ravel(), bins=n_bins, range=(0, n_bins), density=True)

    hist = l2_normalize(hist.astype(np.float32))

    return hist