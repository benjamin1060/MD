# 8. HẠN CHẾ CỦA HỆ THỐNG

## 8.1 Hạn chế xử lý tiền xử lý ảnh

* **Tách nền đơn sơ**: Chỉ dùng HSV threshold (S<25, V>245), không xử lý nền phức tạp. Khi nền gần màu động vật hoặc chiếu sáng không đều, dễ tách nhầm.
* **Không chuẩn hóa ánh sáng**: Không có white balance, contrast enhancement, nên ảnh có điều kiện ánh sáng khác nhau sẽ cho kết quả khác.
* **Kích thước cố định**: Resize tất cả ảnh về 224×224 với padding trắng, có thể làm mất thông tin hoặc thêm nhiễu.

## 8.2 Hạn chế về đặc trưng

* **HOG quá lớn**: 3780D chiếm ưu thế so với các đặc trưng khác (LBP 10D, Hu 7D). Có thể dẫn đến overfitting với texture.
* **Trọng số cố định**: HOG=0.30, LBP=0.25, Spatial_Color=0.20 không tối ưu cho các loài khác nhau. Giraffe cần hình dạng, Panda cần màu.
* **Color Histogram không nhạy vị trí**: Histogram mô tả toàn cục, không nắm bắt vị trí màu trong ảnh.
* **Chỉ 2 metric**: L2 và Cosine, không hỗ trợ Chi-Squared hay các metric phù hợp hơn cho histogram.

## 8.3 Hạn chế CSDL

* **Không indexing**: PostgreSQL pgvector không dùng HNSW/IVF, tìm kiếm O(n) chậm khi dataset lớn.
* **Không metadata phong phú**: Chỉ lưu ID ảnh, không lưu category, file path, metadata khác.
* **Mất features thô**: Chỉ lưu vector đã chuẩn hóa, không thể reindex với trọng số khác mà không tính toán lại.

## 8.4 Hạn chế giao diện và mở rộng

* **PyQt6 desktop app**: Không web-based, khó sử dụng từ xa hoặc mobile.
* **Không giải thích kết quả**: Người dùng không biết feature nào đóng góp kết quả cao nhất.
* **Không support batch search**: Chỉ tìm 1 ảnh tại 1 lần, không tìm hàng loạt.
* **Dataset lock-in**: Tất cả trọng số và scaler fit trên dataset cụ thể, khó mở rộng sang dataset/loài khác.

---

# 9. KẾT LUẬN

## 9.1 Tóm tắt kết quả đạt được

Nhóm chúng em đã xây dựng thành công một hệ thống **tìm kiếm ảnh dựa trên nội dung (Content-Based Image Retrieval - CBIR)** sử dụng các kỹ thuật trích đặc trưng cổ điển kết hợp với PostgreSQL vector database.

**Các thành tựu chính:**

* **Pipeline đầy đủ**: Từ ảnh đầu vào → tiền xử lý → trích 6 nhóm đặc trưng → so sánh vector → top-5 kết quả
* **6 loại đặc trưng**: Color Histogram, Spatial Color Histogram, Color Moments, LBP, Hu Moments, HOG
* **Cơ sở dữ liệu**: PostgreSQL + pgvector, hỗ trợ 2 metric (L2, Cosine) với fallback
* **Giao diện**: Ứng dụng PyQt6 desktop, hỗ trợ drag-drop ảnh, xem preview, điều chỉnh tham số tìm kiếm
* **Tính linh hoạt**: Hỗ trợ priority feature, fallback metric, top-K configurable

## 9.2 Đóng góp kỹ thuật

* **Tích hợp đặc trưng**: Kết hợp thành công 6 loại đặc trưng khác nhau (color, texture, shape) vào một hệ thống unified
* **PostgreSQL pgvector**: Sử dụng native vector type thay vì external service (ChromaDB, Pinecone)
* **PyQt6 GUI**: Xây dựng giao diện desktop chuyên nghiệp với file dialog, image preview, result grid
* **Cấu hình động**: Cho phép người dùng thay đổi metric, top-k, priority feature mà không khởi động lại

## 9.3 Hướng cải thiện

**Ngắn hạn:**
1. Cải thiện tách nền: Dùng GrabCut hoặc edge-based methods thay HSV threshold
2. Chuẩn hóa ánh sáng: Thêm CLAHE (Contrast Limited Adaptive Histogram Equalization)
3. Giảm HOG dimension: PCA HOG từ 3780D xuống 256D để cân bằng với các đặc trưng khác
4. Tuning trọng số: Sử dụng learning-to-rank để tối ưu weights dựa trên ground truth

**Trung hạn:**
1. Vector indexing: Implement HNSW hoặc IVF trong PostgreSQL cho O(log n) search
2. Explainability: Hiển thị contribution của từng feature group
3. Batch search: Hỗ trợ tìm hàng loạt ảnh cùng lúc
4. Deep features: Thêm pre-trained ResNet/CLIP embeddings

**Dài hạn:**
1. Learning-based retrieval: Fine-tune Siamese networks với metric learning
2. Multi-modal: Hỗ trợ text query + image query kết hợp
3. Web app: Chuyển sang FastAPI + React để sử dụng từ web/mobile
4. Active learning: Tích hợp feedback loop từ người dùng để liên tục cải thiện

## 9.4 Kết luận

Hệ thống CBIR được xây dựng chứng minh rằng các kỹ thuật trích đặc trưng cổ điển vẫn hiệu quả cho bài toán tìm kiếm ảnh, đặc biệt trong bối cảnh **không có dataset lớn để huấn luyện deep learning**.

Kiến trúc ba lớp (GUI ↔ Feature Extraction ↔ Vector Database) cho phép dễ dàng nâng cấp từng thành phần. PostgreSQL pgvector cung cấp giải pháp lightweight, self-hosted thay vì phụ thuộc vào external cloud services.

Mặc dù còn hạn chế (tách nền đơn sơ, không indexing, trọng số cố định), nhưng nền tảng này đủ để demo công năng cơ bản và mở đường cho các cải tiến trong tương lai.

Những kiến thức nhóm học được trong dự án này bao gồm:
- Lựa chọn và kết hợp đặc trưng hình ảnh phù hợp
- Thiết kế cơ sở dữ liệu vector hiệu quả
- Xây dựng giao diện desktop chuyên nghiệp với PyQt
- Kỹ năng tối ưu hóa hiệu suất truy vấn

Hy vọng hệ thống này là điểm khởi đầu tốt cho các hướng nghiên cứu sâu hơn về content-based retrieval, metric learning, và multimodal search trong tương lai.
