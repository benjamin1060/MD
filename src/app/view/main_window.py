from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QCursor, QDragEnterEvent, QDropEvent, QPixmap
from PyQt6.QtWidgets import (
	QCheckBox,
	QComboBox,
	QFrame,
	QGridLayout,
	QHBoxLayout,
	QLabel,
	QMainWindow,
	QPushButton,
	QScrollArea,
	QSpinBox,
	QTabWidget,
	QVBoxLayout,
	QWidget,
)

from src.config import setting


class DropImageFrame(QFrame):
	clicked = pyqtSignal()
	fileDropped = pyqtSignal(str)

	def __init__(self, parent=None):
		super().__init__(parent)
		self.setAcceptDrops(True)
		self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
		self.setFrameShape(QFrame.Shape.StyledPanel)
		self.setStyleSheet(
			"QFrame { border: 2px dashed #8e8e8e; border-radius: 10px; background: #f8f8f8; }"
		)

		layout = QVBoxLayout(self)
		layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

		self.plus_label = QLabel("+")
		self.plus_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
		self.plus_label.setStyleSheet("font-size: 48px; color: #666;")

		self.hint_label = QLabel("Keo & tha anh vao day\nhoac bam de chon tep")
		self.hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
		self.hint_label.setStyleSheet("color: #666;")

		self.preview_label = QLabel()
		self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
		self.preview_label.setFixedSize(220, 220)
		self.preview_label.setStyleSheet("background: #ffffff; border-radius: 8px;")
		self.preview_label.hide()
		self._original_pixmap = None

		self.plus_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
		self.hint_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
		self.preview_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)

		layout.addWidget(self.plus_label)
		layout.addWidget(self.hint_label)
		layout.addWidget(self.preview_label)

	def set_image(self, file_path):
		pixmap = QPixmap(file_path)
		if pixmap.isNull():
			return
		self._original_pixmap = pixmap
		self._refresh_preview()
		self.plus_label.hide()
		self.hint_label.hide()
		self.preview_label.show()

	def _refresh_preview(self):
		if self._original_pixmap is None or self._original_pixmap.isNull():
			return
		scaled = self._original_pixmap.scaled(
			self.preview_label.width(),
			self.preview_label.height(),
			Qt.AspectRatioMode.KeepAspectRatio,
			Qt.TransformationMode.SmoothTransformation,
		)
		self.preview_label.setPixmap(scaled)

	def clear_image(self):
		self.preview_label.clear()
		self.preview_label.hide()
		self._original_pixmap = None
		self.plus_label.show()
		self.hint_label.show()

	def mousePressEvent(self, event):
		if event.button() == Qt.MouseButton.LeftButton:
			self.clicked.emit()
		super().mousePressEvent(event)

	def dragEnterEvent(self, event: QDragEnterEvent):
		mime = event.mimeData()
		if mime.hasUrls() and any(url.isLocalFile() for url in mime.urls()):
			event.acceptProposedAction()
		else:
			event.ignore()

	def dropEvent(self, event: QDropEvent):
		urls = event.mimeData().urls()
		local_files = [url.toLocalFile() for url in urls if url.isLocalFile()]
		if local_files:
			self.fileDropped.emit(local_files[0])
			event.acceptProposedAction()
		else:
			event.ignore()

	def resizeEvent(self, event):
		super().resizeEvent(event)


class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("Animal Image Search")
		self.resize(1200, 720)

		root = QWidget()
		self.setCentralWidget(root)

		grid = QGridLayout(root)
		grid.setContentsMargins(12, 12, 12, 12)
		grid.setHorizontalSpacing(12)
		grid.setColumnStretch(0, 3)
		grid.setColumnStretch(1, 7)

		self._build_left_panel(grid)
		self._build_right_panel(grid)

	def _build_left_panel(self, grid):
		left_frame = QFrame()
		left_frame.setFrameShape(QFrame.Shape.StyledPanel)
		left_layout = QVBoxLayout(left_frame)
		left_layout.setContentsMargins(12, 12, 12, 12)
		left_layout.setSpacing(10)

		self.drop_frame = DropImageFrame()
		self.drop_frame.setMinimumHeight(260)

		self.search_button = QPushButton("Tim kiem")
		self.search_button.setMinimumHeight(40)

		params_title = QLabel("Thong so tim kiem")
		params_title.setStyleSheet("font-weight: bold;")

		top_k_row = QHBoxLayout()
		top_k_label = QLabel("Top K")
		self.top_k_spin = QSpinBox()
		self.top_k_spin.setRange(1, 200)
		self.top_k_spin.setValue(5)
		top_k_row.addWidget(top_k_label)
		top_k_row.addWidget(self.top_k_spin)

		metric_row = QHBoxLayout()
		metric_label = QLabel("Metric")
		self.metric_combo = QComboBox()
		self.metric_combo.addItems(["l2", "cosine"])
		metric_row.addWidget(metric_label)
		metric_row.addWidget(self.metric_combo)

		fallback_row = QHBoxLayout()
		self.fallback_checkbox = QCheckBox("Bat fallback")
		self.fallback_checkbox.setChecked(True)
		self.fallback_metric_combo = QComboBox()
		self.fallback_metric_combo.addItems(["cosine", "l2"])
		fallback_row.addWidget(self.fallback_checkbox)
		fallback_row.addWidget(self.fallback_metric_combo)

		priority_row = QHBoxLayout()
		priority_label = QLabel("Uu tien")
		self.priority_feature_combo = QComboBox()
		self.priority_feature_combo.addItems(list(setting.PRIORITY_FEATURE_OPTIONS))
		self.priority_feature_combo.setCurrentText(setting.SEARCH_PRIORITY_FEATURE)
		priority_row.addWidget(priority_label)
		priority_row.addWidget(self.priority_feature_combo)

		left_layout.addWidget(self.drop_frame)
		left_layout.addWidget(self.search_button)
		left_layout.addWidget(params_title)
		left_layout.addLayout(top_k_row)
		left_layout.addLayout(metric_row)
		left_layout.addLayout(fallback_row)
		left_layout.addLayout(priority_row)
		left_layout.addStretch(1)

		grid.addWidget(left_frame, 0, 0)

	def _build_right_panel(self, grid):
		right_frame = QFrame()
		right_frame.setFrameShape(QFrame.Shape.StyledPanel)
		right_layout = QVBoxLayout(right_frame)
		right_layout.setContentsMargins(12, 12, 12, 12)
		right_layout.setSpacing(10)

		self.result_tabs = QTabWidget()

		results_tab = QWidget()
		results_layout = QVBoxLayout(results_tab)
		results_layout.setContentsMargins(8, 8, 8, 8)
		results_layout.setSpacing(8)

		header = QLabel("Ket qua tim kiem")
		header.setStyleSheet("font-weight: bold; font-size: 16px;")

		self.meta_label = QLabel("")
		self.meta_label.setStyleSheet("color: #555; font-size: 11px;")

		self.empty_label = QLabel("Chua co ket qua")
		self.empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
		self.empty_label.setStyleSheet("color: #777;")

		self.results_scroll = QScrollArea()
		self.results_scroll.setWidgetResizable(True)
		self.results_scroll.hide()

		self.results_container = QWidget()
		self.results_grid = QGridLayout(self.results_container)
		self.results_grid.setContentsMargins(0, 0, 0, 0)
		self.results_grid.setHorizontalSpacing(10)
		self.results_grid.setVerticalSpacing(10)
		self.results_scroll.setWidget(self.results_container)

		results_layout.addWidget(header)
		results_layout.addWidget(self.meta_label)
		results_layout.addWidget(self.empty_label)
		results_layout.addWidget(self.results_scroll)

		process_tab = QWidget()
		process_layout = QVBoxLayout(process_tab)
		process_layout.setContentsMargins(8, 8, 8, 8)
		process_layout.setSpacing(8)

		self.process_scroll = QScrollArea()
		self.process_scroll.setWidgetResizable(True)
		self.process_container = QWidget()
		self.process_grid = QVBoxLayout(self.process_container)
		self.process_grid.setContentsMargins(0, 0, 0, 0)
		self.process_grid.setSpacing(8)
		self.process_scroll.setWidget(self.process_container)
		process_layout.addWidget(self.process_scroll)

		self.result_tabs.addTab(results_tab, "Ket qua tim kiem")
		self.result_tabs.addTab(process_tab, "Chi tiet xu ly")

		right_layout.addWidget(self.result_tabs)

		grid.addWidget(right_frame, 0, 1)

	def set_selected_image(self, file_path):
		self.drop_frame.set_image(file_path)

	def get_search_params(self):
		return {
			"top_k": int(self.top_k_spin.value()),
			"metric": self.metric_combo.currentText(),
			"enable_fallback": bool(self.fallback_checkbox.isChecked()),
			"fallback_metric": self.fallback_metric_combo.currentText(),
			"priority_feature": self.priority_feature_combo.currentText(),
		}

	def _clear_gallery(self):
		while self.results_grid.count():
			item = self.results_grid.takeAt(0)
			widget = item.widget()
			if widget is not None:
				widget.deleteLater()

	def _build_result_card(self, image_path, image_id, score, similarities):
		card = QFrame()
		card.setFrameShape(QFrame.Shape.StyledPanel)
		card_layout = QVBoxLayout(card)
		card_layout.setContentsMargins(8, 8, 8, 8)
		card_layout.setSpacing(6)

		img_label = QLabel()
		img_label.setFixedSize(180, 180)
		img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
		img_label.setStyleSheet("background: #f2f2f2;")

		pixmap = QPixmap(image_path)
		if pixmap.isNull():
			img_label.setText("Khong doc duoc anh")
		else:
			scaled = pixmap.scaled(
				img_label.width(),
				img_label.height(),
				Qt.AspectRatioMode.KeepAspectRatio,
				Qt.TransformationMode.SmoothTransformation,
			)
			img_label.setPixmap(scaled)

		short_id = str(image_id)
		if len(short_id) > 40:
			short_id = "..." + short_id[-37:]
		id_label = QLabel(short_id)
		id_label.setWordWrap(True)
		id_label.setStyleSheet("font-size: 10px; color: #555;")

		score_label = QLabel(f"Score: {score:.6f}")
		score_label.setStyleSheet("font-weight: bold;")

		similarity_lines = []
		for key, value in similarities.items():
			pretty_key = key.replace("_", " ")
			similarity_lines.append(f"{pretty_key}: {value * 100:.2f}%")
		similarity_label = QLabel("\n".join(similarity_lines))
		similarity_label.setWordWrap(True)
		similarity_label.setStyleSheet("color: #444; font-size: 11px;")

		card_layout.addWidget(img_label)
		card_layout.addWidget(id_label)
		card_layout.addWidget(score_label)
		card_layout.addWidget(similarity_label)

		return card

	def show_results(self, results, metric, query_vector_dim):
		self._clear_gallery()
		self.result_tabs.setCurrentIndex(0)

		if not results:
			self.meta_label.setText("")
			self.empty_label.setText("Khong tim thay ket qua")
			self.empty_label.show()
			self.results_scroll.hide()
			return

		self.meta_label.setText(f"Metric: {metric}  |  Vector dim: {query_vector_dim}  |  {len(results)} ket qua")

		for idx, item in enumerate(results):
			row = idx // 3
			col = idx % 3
			card = self._build_result_card(
				item.get("image_path", ""),
				item.get("id", ""),
				float(item.get("score", 0.0)),
				item.get("similarities", {}),
			)
			self.results_grid.addWidget(card, row, col)

		self.empty_label.hide()
		self.results_scroll.show()

	def clear_results(self):
		self.meta_label.setText("")
		self._clear_gallery()
		self.empty_label.setText("Chua co ket qua")
		self.empty_label.show()
		self.results_scroll.hide()
		self._clear_process_details()

	def _clear_process_details(self):
		while self.process_grid.count():
			item = self.process_grid.takeAt(0)
			widget = item.widget()
			if widget is not None:
				widget.deleteLater()

	def show_process_details(self, details):
		self._clear_process_details()

		original_label = QLabel("Anh goc duoc tai:")
		original_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
		self.process_grid.addWidget(original_label)

		if details.get("original_image_path"):
			original_img = QLabel()
			original_img.setFixedSize(200, 200)
			original_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
			original_img.setStyleSheet("background: #f2f2f2; border: 1px solid #ddd;")
			pixmap = QPixmap(details["original_image_path"])
			if not pixmap.isNull():
				scaled = pixmap.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatio,
									   Qt.TransformationMode.SmoothTransformation)
				original_img.setPixmap(scaled)
			self.process_grid.addWidget(original_img)

		if details.get("processed_image_path"):
			processed_label = QLabel("Anh sau xu ly va chuan hoa:")
			processed_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
			self.process_grid.addWidget(processed_label)

			processed_img = QLabel()
			processed_img.setFixedSize(200, 200)
			processed_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
			processed_img.setStyleSheet("background: #f2f2f2; border: 1px solid #ddd;")
			pixmap = QPixmap(details["processed_image_path"])
			if not pixmap.isNull():
				scaled = pixmap.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatio,
									   Qt.TransformationMode.SmoothTransformation)
				processed_img.setPixmap(scaled)
			self.process_grid.addWidget(processed_img)

		if details.get("features"):
			features_label = QLabel("Dac trung trich xuat:")
			features_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
			self.process_grid.addWidget(features_label)

			for feature_name, feature_info in details["features"].items():
				name_label = QLabel(feature_name.replace("_", " ").title())
				name_label.setStyleSheet("font-weight: bold; color: #0066cc; margin-top: 6px;")
				self.process_grid.addWidget(name_label)

				if isinstance(feature_info, dict):
					stats_text = (
						f"Kich thuoc: {feature_info.get('shape', 'N/A')}  |  "
						f"Min: {feature_info.get('min', 0):.4f}  |  "
						f"Max: {feature_info.get('max', 0):.4f}  |  "
						f"Mean: {feature_info.get('mean', 0):.4f}"
					)
					stats_label = QLabel(stats_text)
					stats_label.setStyleSheet("color: #555; font-size: 10px;")
					self.process_grid.addWidget(stats_label)

					if feature_info.get("image_path"):
						feature_img = QLabel()
						feature_img.setFixedSize(300, 150)
						feature_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
						feature_img.setStyleSheet("background: #ffffff; border: 1px solid #ccc;")
						pixmap = QPixmap(feature_info["image_path"])
						if not pixmap.isNull():
							scaled = pixmap.scaled(300, 150, Qt.AspectRatioMode.KeepAspectRatio,
												   Qt.TransformationMode.SmoothTransformation)
							feature_img.setPixmap(scaled)
						self.process_grid.addWidget(feature_img)

		self.process_grid.addStretch(1)
	