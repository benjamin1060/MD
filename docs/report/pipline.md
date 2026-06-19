Pipline:
(1) Chuẩn bị và build DB: Ảnh thu thập từ nhiều nguồn -> YOLO detect -> Crop bỏ bớt background -> resize -> trích xuất đặc trưng -> lưu vào vector database
(2) Tìm kiếm: Ảnh input -> standard_image.py (bao gồm loại bỏ nền) -> trích xuất -> tìm kiếm theo vector DB bằng <-> hoặc <=>