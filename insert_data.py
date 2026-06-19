import os
import cv2
import numpy as np
from tqdm import tqdm
from pathlib import Path

from src.config import setting
from src.database.connection import get_connection
from src.database.pgvector_repo import PGVectorRepo
from src.domain.feature_extractor import extract_feature_groups
from src.domain.pca_utils import build_combined_vector, ensure_vector_dim, fit_pca, save_pca_model
from src.domain.standard_image import standardize_image


def insert_data_to_db(pgvector_repo, image_dir):
    all_images = []
    for class_name in sorted(os.listdir(image_dir)):
        class_dir = os.path.join(image_dir, class_name)
        if not os.path.isdir(class_dir):
            continue
        for filename in os.listdir(class_dir):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                all_images.append((class_name, class_dir, filename))

    print(f"Found {len(all_images)} images across {len(set(c for c, _, _ in all_images))} classes")

    records = []
    skipped = 0
    for class_name, class_dir, filename in tqdm(all_images, desc="Extracting"):
        image_path = os.path.join(class_dir, filename)
        try:
            # Giữ alpha channel để đồng nhất với ảnh query sau khi chuẩn hóa
            image_raw = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
            if image_raw is None:
                raise ValueError("cv2.imread returned None")

            # Đồng nhất pipeline với search: composite alpha + crop + resize
            image = standardize_image(image_raw, target_size=setting.IMAGE_TARGET_SIZE)

            feature_groups = extract_feature_groups(image)
            records.append(
                {
                    "img_path": str(Path(image_path).resolve()),
                    "class_name": class_name,
                    "filename": filename,
                    "feature_groups": feature_groups,
                    "combined": build_combined_vector(feature_groups),
                }
            )
        except Exception as e:
            print(f"[SKIP] {image_path}: {e}")
            skipped += 1
    if not records:
        print("Không có dữ liệu hợp lệ để insert")
        return

    use_pca = bool(setting.PCA_ENABLED)
    transformed = None
    if use_pca:
        matrix = np.stack([record["combined"] for record in records], axis=0)
        pca_model, transformed = fit_pca(matrix, setting.PCA_COMPONENTS)
        save_pca_model(pca_model, setting.PCA_MODEL_PATH)
        print(
            f"PCA fitted: in_dim={matrix.shape[1]}, out_dim={transformed.shape[1]}, "
            f"explained_var={float(np.sum(pca_model.explained_variance_ratio_)):.4f}"
        )
        print(f"Saved PCA model to: {setting.PCA_MODEL_PATH}")

    for index, record in enumerate(tqdm(records, desc="Inserting")):
        payload = {
            "img_path": record["img_path"],
            **record["feature_groups"],
        }
        if use_pca and transformed is not None:
            payload["pca_features"] = ensure_vector_dim(transformed[index], setting.PCA_COMPONENTS)

        pgvector_repo.insert_vector(payload)

    print(f"Done. Inserted {len(records)}/{len(all_images)}, skipped {skipped}")


db = get_connection()
pgvector_repo = PGVectorRepo(db)
insert_data_to_db(pgvector_repo, './data/')