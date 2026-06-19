import os
import cv2
from pathlib import Path
import tempfile
import numpy as np

from PyQt6.QtWidgets import QFileDialog, QMessageBox

from src.config import setting
from src.engine.search_image import search_image
from src.domain.feature_extractor import extract_feature_groups
from src.domain.standard_image import standardize_image


class AppController:
	def __init__(self, view):
		self.view = view
		self.current_image_path = None
		self.temp_files = []
		self._wire_events()

	def _wire_events(self):
		self.view.drop_frame.clicked.connect(self.choose_image_file)
		self.view.drop_frame.fileDropped.connect(self.on_image_dropped)
		self.view.search_button.clicked.connect(self.on_search_clicked)

	def choose_image_file(self):
		file_path, _ = QFileDialog.getOpenFileName(
			self.view,
			"Chọn ảnh",
			"",
			"Images (*.png *.jpg *.jpeg *.bmp *.webp)",
		)
		if file_path:
			self.set_current_image(file_path)

	def on_image_dropped(self, file_path):
		self.set_current_image(file_path)

	def set_current_image(self, file_path):
		self.current_image_path = file_path
		self.view.set_selected_image(file_path)
		self.view.clear_results()
		self._cleanup_temp_files()

	def _cleanup_temp_files(self):
		for tmp_file in self.temp_files:
			try:
				if os.path.exists(tmp_file):
					os.remove(tmp_file)
			except:
				pass
		self.temp_files = []

	def _apply_search_config(self):
		params = self.view.get_search_params()
		setting.SEARCH_TOP_K = params["top_k"]
		setting.SEARCH_METRIC = params["metric"]
		setting.SEARCH_ENABLE_FALLBACK = params["enable_fallback"]
		setting.SEARCH_FALLBACK_METRIC = params["fallback_metric"]
		setting.SEARCH_PRIORITY_FEATURE = params["priority_feature"]

	def on_search_clicked(self):
		if not self.current_image_path:
			QMessageBox.warning(self.view, "Thiếu ảnh", "Vui lòng chọn ảnh trước khi tìm kiếm.")
			return

		self._apply_search_config()

		try:
			image_raw = cv2.imread(self.current_image_path, cv2.IMREAD_UNCHANGED)
			if image_raw is None:
				QMessageBox.critical(self.view, "Lỗi ảnh", "Không thể đọc ảnh đã chọn.")
				return

			standardized = standardize_image(image_raw, target_size=setting.IMAGE_TARGET_SIZE)

			with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_processed:
				cv2.imwrite(tmp_processed.name, standardized)
				processed_image_path = tmp_processed.name
				self.temp_files.append(processed_image_path)

			feature_groups = extract_feature_groups(standardized)
			features_details = self._extract_feature_details(feature_groups)

			response = search_image(self.current_image_path)
			image_results = self._to_image_results(response.get("results", []))

			self.view.show_results(
				image_results,
				response.get("metric", ""),
				response.get("query_vector_dim", 0),
			)

			self.view.show_process_details({
				"original_image_path": self.current_image_path,
				"processed_image_path": processed_image_path,
				"features": features_details,
			})

		except Exception as exc:
			QMessageBox.critical(self.view, "Lỗi tìm kiếm", str(exc))

	def _extract_feature_details(self, feature_groups):
		details = {}
		for feature_name, feature_vector in feature_groups.items():
			fv = np.asarray(feature_vector, dtype=np.float32).ravel()
			stats = {
				"shape": str(fv.shape),
				"min": float(np.min(fv)) if fv.size > 0 else 0.0,
				"max": float(np.max(fv)) if fv.size > 0 else 0.0,
				"mean": float(np.mean(fv)) if fv.size > 0 else 0.0,
			}
			vis_path = self._visualize_feature(feature_name, fv)
			if vis_path:
				stats["image_path"] = vis_path
			details[feature_name] = stats
		return details

	def _visualize_feature(self, feature_name, feature_vector):
		import matplotlib
		matplotlib.use('Agg')
		import matplotlib.pyplot as plt

		try:
			fig, ax = plt.subplots(figsize=(6, 3), dpi=80)

			if feature_name in ("color_histogram", "spatial_color_histogram"):
				fv = feature_vector[:min(len(feature_vector), 128)]
				ax.bar(range(len(fv)), fv, color='steelblue', width=0.8)
				ax.set_title(f"{feature_name.replace('_', ' ').title()}")
				ax.set_ylabel("Tần suất")
				ax.set_xlabel("Bin")

			elif feature_name == "lbp_histogram":
				fv = feature_vector[:min(len(feature_vector), 10)]
				ax.bar(range(len(fv)), fv, color='coral', width=0.8)
				ax.set_title("LBP Histogram")
				ax.set_ylabel("Tần suất")
				ax.set_xlabel("Bin")

			elif feature_name == "hog_features":
				fv_sample = feature_vector[:min(len(feature_vector), 36)]
				ax.bar(range(len(fv_sample)), fv_sample, color='green', width=0.8)
				ax.set_title("HOG Features (sample)")
				ax.set_ylabel("Giá trị")
				ax.set_xlabel("Feature")

			else:
				fv_sample = feature_vector[:min(len(feature_vector), 50)]
				ax.plot(fv_sample, marker='o', linestyle='-', color='purple', markersize=4)
				ax.set_title(f"{feature_name.replace('_', ' ').title()}")
				ax.set_ylabel("Giá trị")
				ax.set_xlabel("Index")

			ax.grid(True, alpha=0.3)
			plt.tight_layout()

			with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_vis:
				plt.savefig(tmp_vis.name, dpi=80, bbox_inches='tight')
				self.temp_files.append(tmp_vis.name)
				plt.close(fig)
				return tmp_vis.name

		except Exception:
			plt.close('all')
			return None

	def _resolve_image_path(self, image_path):
		if not image_path:
			return ""

		normalized = image_path.replace("\\", "/").strip()
		path_obj = Path(normalized)

		candidates = []

		if path_obj.is_absolute():
			candidates.append(path_obj)
		else:
			image_root = Path(setting.SEARCH_IMAGE_ROOT)
			candidates.append(image_root / path_obj)
			candidates.append(Path(setting.PROJECT_ROOT) / path_obj)
			if normalized.startswith("data/"):
				candidates.append(Path(setting.PROJECT_ROOT) / normalized)
			else:
				candidates.append(Path(setting.PROJECT_ROOT) / "data" / path_obj)
			candidates.append(Path.cwd() / path_obj)

		for candidate in candidates:
			if candidate.exists():
				return str(candidate.resolve())

		return normalized

	def _to_image_results(self, results):
		mapped = []
		for item in results:
			image_id = item.get("id")
			img_path = item.get("img_path", "")
			raw_similarities = item.get("similarities", {}) or {}
			similarities = {k: float(v) for k, v in raw_similarities.items()}
			if not img_path:
				img_path = self._resolve_image_path(str(image_id))
			mapped.append({
				"id": image_id,
				"score": float(item.get("score", 0.0)),
				"image_path": img_path,
				"similarities": similarities,
			})
		return mapped
