from pathlib import Path

import joblib
import numpy as np
from sklearn.decomposition import PCA

from src.domain.feature_extractor import FEATURE_ORDER


def build_combined_vector(feature_groups):
    parts = [np.asarray(feature_groups[name], dtype=np.float32).ravel() for name in FEATURE_ORDER]
    return np.concatenate(parts, axis=0)


def fit_pca(vectors, n_components):
    matrix = np.asarray(vectors, dtype=np.float32)
    if matrix.ndim != 2:
        raise ValueError("vectors must be a 2D array")

    n_samples, n_features = matrix.shape
    effective_components = min(int(n_components), int(n_samples), int(n_features))
    if effective_components < 2:
        raise ValueError("Not enough samples/features to fit PCA")

    pca = PCA(n_components=effective_components, svd_solver="auto", random_state=42)
    transformed = pca.fit_transform(matrix)
    return pca, transformed.astype(np.float32)


def transform_with_pca(pca_model, vector):
    row = np.asarray(vector, dtype=np.float32).reshape(1, -1)
    transformed = pca_model.transform(row)
    return transformed.ravel().astype(np.float32)


def ensure_vector_dim(vector, target_dim):
    vec = np.asarray(vector, dtype=np.float32).ravel()
    target_dim = int(target_dim)

    if vec.size == target_dim:
        return vec
    if vec.size > target_dim:
        return vec[:target_dim]

    padded = np.zeros(target_dim, dtype=np.float32)
    padded[: vec.size] = vec
    return padded


def save_pca_model(pca_model, model_path):
    path = Path(model_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pca_model, path)


def load_pca_model(model_path):
    path = Path(model_path)
    if not path.exists():
        return None
    return joblib.load(path)
