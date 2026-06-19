import cv2
import numpy as np
import sys
sys.path.insert(0, ".")

from src.domain.features.hu import calculate_hu_moments
from src.domain.standard_image import standardize_image

test_images = [
    "data/elephant/elephant_32.png",
    "data/tiger/tiger_55.png", 
    "data/camel/camel_1.png",
]

for path in test_images:
    raw = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    print(f"\n{'='*40}")
    print(f"File: {path}")
    print(f"Shape raw (UNCHANGED): {raw.shape}")
    
    # Xem standardize_image nhận vào gì
    bgr = cv2.imread(path)  # imread mặc định — BGR, bỏ alpha
    print(f"Shape khi imread mặc định (BGR): {bgr.shape}, nền: min={bgr.min()}, max={bgr.max()}")
    
    # standardize_image đang nhận bgr hay raw?
    std = standardize_image(raw)
    print(f"Shape sau standardize (từ UNCHANGED): {std.shape}")
    
    hu = calculate_hu_moments(std)
    print(f"Hu moments: {hu}")
    print(f"Hu norm: {np.linalg.norm(hu):.4f}")