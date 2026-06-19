import cv2
import numpy as np

from src.config import setting
from src.database.connection import get_connection
from src.database.pgvector_repo import PGVectorRepo
from src.domain.feature_extractor import DEFAULT_WEIGHTS, FEATURE_ORDER, extract_feature_groups
from src.domain.pca_utils import build_combined_vector, ensure_vector_dim, load_pca_model, transform_with_pca
from src.domain.standard_image import standardize_image


# 1.use cosine similarity to count a similarity score based on distance 
# of feature vector and db vector
def _vector_similarity(query_vector, db_vector, metric):
    # standardize to 1D float32 arrays for distance calculation
    query_vector = np.asarray(query_vector, dtype=np.float32).ravel()
    db_vector = np.asarray(db_vector, dtype=np.float32).ravel() 


    if metric == "cosine":
        # tính tích vô hướng chia cho độ dài 2 vector, 
        # tránh lỗi cả 2 vector đều là zero 
        denominator = (np.linalg.norm(query_vector) * np.linalg.norm(db_vector)) + 1e-8
        return float(np.dot(query_vector, db_vector) / denominator)
# cosine similarity
    distance = np.linalg.norm(query_vector - db_vector)
    return float(1.0 / (1.0 + distance))
# convert to similarity by 1/(1+distance) 

# customizing feature importance asap
def _build_runtime_weights(priority_feature):
    base_weights = {k: float(v) for k, v in DEFAULT_WEIGHTS.items()}

    if priority_feature in (None, "", "none"):
        return base_weights

    if priority_feature not in base_weights:
        return base_weights

    priority_weight = 0.5
    other_keys = [k for k in base_weights.keys() if k != priority_feature]
    old_other_sum = sum(base_weights[k] for k in other_keys)

    new_weights = {priority_feature: priority_weight}
    for key in other_keys:
        ratio = (base_weights[key] / old_other_sum) if old_other_sum > 0 else 0.0
        new_weights[key] = (1.0 - priority_weight) * ratio
# ensure new weights sum to 1.0 and old ratio stays the same
    return new_weights


# 2.calculating similarity score
def _combine_scores(similarities, weights):
    score = 0.0
    total_weight = 0.0
    for feature_name, value in similarities.items():
        # Lấy mỗi điểm nhân với trọng số (weight) tương ứng rồi cộng chúng lại
        weight = weights.get(feature_name, 0.0)
        score += weight * float(value)
        total_weight += weight
        #tính trung bình có trọng số 
    return score / total_weight if total_weight > 0 else 0.0 
    #chia tổng điểm cho tổng trọng số
    #tránh lỗi chia cho 0 nếu tất cả trọng số đều là 0


def _is_in_distribution(pca_model, original_vector, pca_vector, threshold=None):
    if threshold is None:
        threshold = float(getattr(setting, "PCA_OOD_THRESHOLD", 0.3))
    reconstructed = pca_model.inverse_transform(pca_vector.reshape(1, -1)).ravel()
    original = np.asarray(original_vector, dtype=np.float32).ravel()
    norm = np.linalg.norm(original)
    error = np.linalg.norm(original - reconstructed) / (norm + 1e-8)
    return error <= threshold


def search_image(image_path: str):
    image_raw = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    if image_raw is None:
        raise ValueError(f"Không đọc được ảnh: {image_path}")

    standardized = standardize_image(image_raw, target_size=setting.IMAGE_TARGET_SIZE)
    query_features = extract_feature_groups(standardized)
    query_combined = build_combined_vector(query_features)

    pca_model = load_pca_model(setting.PCA_MODEL_PATH) if setting.PCA_ENABLED else None
    query_pca = None
    pca_usable = False
    if pca_model is not None:
        raw_pca = transform_with_pca(pca_model, query_combined)
        if raw_pca is not None:
            query_pca = ensure_vector_dim(raw_pca, setting.PCA_COMPONENTS)
            pca_usable = _is_in_distribution(pca_model, query_combined, query_pca)

    db = get_connection()  # get connection to database
    repo = PGVectorRepo(db)
#
    try:
        metric = setting.SEARCH_METRIC
        top_k = setting.SEARCH_TOP_K
        runtime_weights = _build_runtime_weights(setting.SEARCH_PRIORITY_FEATURE)

        rows = repo.fetch_all_features() # pulling all feature vectors from db
        results = []

        # 1.loop through db vectors, calculate similarity score, and store results
        for row in rows: 
            similarities = {}
            for feature_name in FEATURE_ORDER:
                similarities[feature_name] = _vector_similarity( # calculate 6 feature similarities
                    query_features[feature_name],
                    row[feature_name],
                    metric,
                )

            pca_similarity = None
            if pca_usable and query_pca is not None and row.get("pca_features") is not None:
                pca_similarity = _vector_similarity(query_pca, row["pca_features"], metric)
                similarities["pca_features"] = pca_similarity
                
            #2. combine feature similarities into final score using runtime weights
            base_score = _combine_scores(similarities, runtime_weights)
            if pca_similarity is not None:
                blend = float(setting.PCA_SCORE_BLEND)
                score = (1.0 - blend) * base_score + blend * pca_similarity
            else:
                score = base_score

            results.append(
                {
                    "id": row["id"],
                    "img_path": row.get("img_path", ""),
                    "score": score,
                    "similarities": similarities,
                }
            )

        results.sort(key=lambda item: item["score"], reverse=True)
        results = results[:top_k]

        return {
            "metric": metric,
            "top_k": top_k,
            "priority_feature": setting.SEARCH_PRIORITY_FEATURE,
            "pca_used": pca_usable,
            "query_vector_dim": int(sum(np.asarray(query_features[name]).size for name in FEATURE_ORDER)),
            "results": results,
        }
    finally:
        db.close()
