import cv2
import numpy as np
from src.domain.standard_image import image_crop_foreground, l2_normalize, resize_with_padding, validate_image

def calculate_hog(image, cell_size=(8, 8), block_size=(2, 2), nbins=9):
    """
    Tính toán HOG (Histogram of Oriented Gradients) cho một hình ảnh đầu vào.
    
    Args:
        image (numpy.ndarray): Hình ảnh đầu vào (BGR).
        cell_size (tuple): Kích thước của mỗi cell (chiều cao, chiều rộng).
        block_size (tuple): Kích thước của mỗi block (số cell theo chiều cao, số cell theo chiều rộng).
        nbins (int): Số lượng bins cho histogram.

    Returns:
        numpy.ndarray: Vector đặc trưng HOG đã được tính toán.
    """

    validate_image(image)

    # Tiền xử lý hình ảnh
    image = image_crop_foreground(image)
    img_resize = resize_with_padding(image)
    gray = cv2.cvtColor(img_resize, cv2.COLOR_BGR2GRAY)

    # Tính toán HOG
    hog = cv2.HOGDescriptor(_winSize=(img_resize.shape[1] // cell_size[1] * cell_size[1],
                            img_resize.shape[0] // cell_size[0] * cell_size[0]),
                            _blockSize=(block_size[1] * cell_size[1], block_size[0] * cell_size[0]),
                            _blockStride=(cell_size[1], cell_size[0]),
                            _cellSize=(cell_size[1], cell_size[0]),
                            _nbins=nbins)
    features = hog.compute(gray)
    features = features.flatten().astype(np.float32)
    features = l2_normalize(features)

    return features
