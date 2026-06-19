import numpy as np
from .features import hu, hog, lbp, color_histogram, color_moments

FEATURE_ORDER = (
    "lbp_histogram",
    "hu_moments",
    "hog_features",
    "color_histogram",
    "spatial_color_histogram",
    "color_moments",
)

# Ghi chú về số chiều:
# - lbp_histogram:           10 chiều
# - hu_moments:               7 chiều
# - hog_features:          3780 chiều  (27×27×2×2×9) ← ~85% tổng chiều
# - color_histogram:         128 chiều
# - spatial_color_histogram: 512 chiều
# - color_moments:             9 chiều
# Tổng: ~4446 chiều
# Giải pháp: normalize L2 từng nhóm riêng trước khi đánh trọng số

DEFAULT_WEIGHTS = {
    "hog_features":            0.35,
    "lbp_histogram":           0.30,
    "spatial_color_histogram": 0.18,
    "color_moments":           0.10,
    "color_histogram":         0.05,
    "hu_moments":              0.02,
}


def _normalize_feature(feature_vector, eps=1e-8):
    """
    Normalize vector đặc trưng bằng L2 norm.
    
    Vấn đề: HOG chiếm ~85% số chiều — nếu không normalize sẽ át
    hoàn toàn các đặc trưng khác khi tính khoảng cách.
    Giải pháp: Đưa mỗi nhóm về unit norm trước khi đánh trọng số,
    nhờ đó trọng số w mới thực sự có ý nghĩa điều chỉnh tầm quan trọng.
    """
    fv = np.asarray(feature_vector, dtype=np.float32).ravel()
    norm = np.linalg.norm(fv)
    return fv / (norm + eps)


def extract_feature_groups(image):
    """
    Trích xuất từng nhóm đặc trưng riêng lẻ từ ảnh đầu vào.
    Mỗi nhóm được normalize L2 để cân bằng giữa các feature.

    Returns:
        dict[str, np.ndarray]: mỗi vector đã được normalize về unit norm.
    """
    if image is None:
        raise ValueError("Không có ảnh đầu vào")

    features = {
        "lbp_histogram":           np.asarray(lbp.calculate_lbp_histogram(image),                   dtype=np.float32),
        "hu_moments":              np.asarray(hu.calculate_hu_moments(image),                        dtype=np.float32),
        "hog_features":            np.asarray(hog.calculate_hog(image).flatten(),                    dtype=np.float32),
        "color_histogram":         np.asarray(color_histogram.calculate_color_histogram(image),      dtype=np.float32),
        "spatial_color_histogram": np.asarray(color_histogram.calculate_spatial_color_histogram(image), dtype=np.float32),
        "color_moments":           np.asarray(color_moments.calculate_color_moments(image),          dtype=np.float32),
    }

    # Normalize từng nhóm riêng — return nằm ngoài dict
    return {name: _normalize_feature(vec) for name, vec in features.items()}


def extract_features(image, weights: dict = None):
    """
    Trích xuất và đánh trọng số các đặc trưng từ ảnh đầu vào.

    Args:
        image (np.ndarray): Ảnh đầu vào (BGR).
        weights (dict): Trọng số tùy chỉnh. Nếu None, dùng DEFAULT_WEIGHTS.

    Returns:
        np.ndarray: Vector đặc trưng đã normalize và đánh trọng số.
    """
    groups = extract_feature_groups(image)
    w = weights if weights is not None else DEFAULT_WEIGHTS

    ordered = [groups[name] * w[name] for name in FEATURE_ORDER]
    return np.concatenate(ordered)
# num py array contains grouped and ordered feature vectors
