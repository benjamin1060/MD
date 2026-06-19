from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
IMAGE_TARGET_SIZE = (224, 224)
SEARCH_IMAGE_ROOT = str(PROJECT_ROOT / "data")

SEARCH_TOP_K = 5
SEARCH_METRIC = "l2"  # supported: l2, cosine

# Chọn 1 trong 5 nhóm đặc trưng để ưu tiên khi xếp hạng.
PRIORITY_FEATURE_OPTIONS = (
	"none",
	"hog_features",
	"lbp_histogram",
	"spatial_color_histogram",
	"color_moments",
	"color_histogram",
)
SEARCH_PRIORITY_FEATURE = "none"

# If True, retry with cosine when primary metric has no results.
SEARCH_ENABLE_FALLBACK = True
SEARCH_FALLBACK_METRIC = "cosine"

# PCA settings
PCA_ENABLED = False
PCA_COMPONENTS = 128
PCA_SCORE_BLEND = 0.25
PCA_MODEL_PATH = str(PROJECT_ROOT / "artifacts" / "pca_model.joblib")
