import json

import numpy as np

from src.config import setting

class PGVectorRepo:
    def __init__(self, db):
        self.db = db
        self.table_name = "vectors"
        self.feature_columns = {
            "lbp_histogram": 10,
            "hu_moments": 7,
            "hog_features": 3780,
            "color_histogram": 128,
            "spatial_color_histogram": 512,
            "color_moments": 9,
            "pca_features": setting.PCA_COMPONENTS,
        }
        self._ensure_schema()

    def _ensure_schema(self):
        self._execute("CREATE EXTENSION IF NOT EXISTS vector", commit=True)
        self._execute("DROP TABLE IF EXISTS images CASCADE", commit=True)

        expected_columns = ["id", "img_path", *self.feature_columns.keys()]
        existing_columns = self._get_existing_columns()

        if existing_columns and existing_columns != expected_columns:
            self._execute(f"DROP TABLE IF EXISTS {self.table_name} CASCADE", commit=True)

        if not existing_columns or existing_columns != expected_columns:
            column_defs = ["id SERIAL PRIMARY KEY", "img_path TEXT UNIQUE"]
            for name, dim in self.feature_columns.items():
                column_defs.append(f"{name} VECTOR({dim})")

            self._execute(
                f"""
                CREATE TABLE IF NOT EXISTS {self.table_name} (
                    {', '.join(column_defs)}
                )
                """,
                commit=True,
            )

    def _get_existing_columns(self):
        query = """
            SELECT column_name
            FROM information_schema.columns
            WHERE table_name = %s
            ORDER BY ordinal_position
        """
        with self.db.cursor() as cursor:
            cursor.execute(query, (self.table_name,))
            rows = cursor.fetchall()
        return [row[0] for row in rows]

    def _execute(self, query, params=None, fetchone=False, commit=False):
        try:
            with self.db.cursor() as cursor:
                cursor.execute(query, params)
                result = cursor.fetchone() if fetchone else None

            if commit:
                self.db.commit()

            return result
        except Exception:
            self.db.rollback()
            raise

    def _fetchall(self, query, params=None):
        with self.db.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()

    def _to_pgvector_literal(self, vector):
        vector_np = np.asarray(vector, dtype=np.float32).ravel()
        return "[" + ",".join(str(float(v)) for v in vector_np) + "]"

    def _normalize_metadata(self, metadata):
        # kept for compatibility but not used when img_path is stored in its own column
        if metadata is None:
            return {}
        if isinstance(metadata, dict):
            return metadata
        if isinstance(metadata, str):
            try:
                return json.loads(metadata)
            except json.JSONDecodeError:
                return {"raw": metadata}
        return {"raw": metadata}

    def _get_feature_vector(self, payload, feature_name):
        dim = self.feature_columns[feature_name]
        values = payload.get(feature_name)
        if values is None:
            return np.zeros(dim, dtype=np.float32)

        vec = np.asarray(values, dtype=np.float32).ravel()
        if vec.size != dim:
            raise ValueError(f"Feature '{feature_name}' expects {dim} dims, got {vec.size}")
        return vec

    def insert_vector(self, img_path, vector=None):
        if vector is None and isinstance(img_path, dict):
            payload = img_path
            img_path = payload.get("img_path") or payload.get("image_path") or payload.get("file_path") or payload.get("file_name")
            vector = payload

        if vector is None:
            raise ValueError("vector is required")

        if img_path is None:
            raise ValueError("img_path is required")

        if isinstance(vector, dict):
            payload = vector
        else:
            raise ValueError("vector payload must be a dict of feature columns")

        feature_names = list(self.feature_columns.keys())
        values = [img_path]
        for name in feature_names:
            values.append(self._to_pgvector_literal(self._get_feature_vector(payload, name)))

        column_names = ["img_path", *feature_names]
        value_placeholders = ["%s"] + ["%s::vector" for _ in feature_names]
        update_pairs = ["img_path = EXCLUDED.img_path", *[f"{name} = EXCLUDED.{name}" for name in feature_names]]

        self._execute(
            f"""
            INSERT INTO {self.table_name} ({', '.join(column_names)})
            VALUES ({', '.join(value_placeholders)})
            ON CONFLICT (img_path) DO UPDATE SET
                {', '.join(update_pairs)}
            """,
            tuple(values),
            commit=True,
        )

    def get_vector(self, id_):
        result = self._execute(
            f"SELECT * FROM {self.table_name} WHERE id = %s",
            (id_,),
            fetchone=True,
        )
        if result:
            return result
        return None

    def delete_vector(self, id_):
        self._execute(f"DELETE FROM {self.table_name} WHERE id = %s", (id_,), commit=True)

    def update_vector(self, id_, new_vector):
        if not isinstance(new_vector, dict):
            raise ValueError("new_vector must be a dict of feature columns")
        # update by id: fetch existing img_path then upsert by img_path
        row = self.get_vector(id_)
        if not row:
            raise ValueError("id not found")
        img_path = row[1]
        self.insert_vector(img_path, new_vector)

    def fetch_all_features(self):
        query = f"SELECT id, img_path, {', '.join(self.feature_columns.keys())} FROM {self.table_name}"
        rows = self._fetchall(query)

        results = []
        for row in rows:
            item = {"id": row[0], "img_path": row[1]}
            for index, feature_name in enumerate(self.feature_columns.keys(), start=2):
                item[feature_name] = np.asarray(row[index])
            results.append(item)

        return results
