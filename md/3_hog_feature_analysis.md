# Phân tích nguyên nhân giá trị HOG Feature nhỏ

**Câu hỏi:** *hog feature: giá trị nhỏ, đang là 0 hết, giá trị rất nhỏ, tại sao?*

**Trả lời:**
Việc các giá trị trong vector đặc trưng HOG (Histogram of Oriented Gradients) rất nhỏ hoặc gần bằng 0 là một hiện tượng có thể xảy ra và thường xuất phát từ sự kết hợp của các yếu tố sau: bản chất của thuật toán HOG, quá trình chuẩn hóa, và đặc điểm của ảnh đầu vào.

### 1. Chuẩn hóa trong Block (Block Normalization)

Đây là nguyên nhân chính và quan trọng nhất.

-   **Bản chất của HOG:** Thuật toán HOG không sử dụng trực tiếp giá trị gradient. Thay vào đó, nó nhóm các cell (ví dụ: 8x8 pixel) thành các block lớn hơn (ví dụ: 2x2 cell). Sau đó, một vector được tạo bằng cách nối các histogram của tất cả các cell trong block đó. **Vector của block này sau đó được chuẩn hóa**, ví dụ như chuẩn hóa L2.
-   **Mã nguồn của bạn:** Trong `src/domain/features/hog.py`, bạn đang sử dụng `block_norm="L2-Hys"` (một biến thể của L2) từ thư viện `scikit-image`.
    ```python
    (H, hogImage) = feature.hog(..., block_norm="L2-Hys", ...)
    ```
-   **Tác động:** Quá trình chuẩn hóa này chia mỗi giá trị trong vector của block cho độ lớn (norm) của toàn bộ vector đó. Mục đích là để làm cho đặc trưng HOG **bất biến với sự thay đổi về ánh sáng và độ tương phản**. Nếu một vùng ảnh sáng hơn, tất cả các gradient trong đó sẽ lớn hơn, nhưng sau khi chuẩn hóa block, ảnh hưởng này sẽ bị triệt tiêu. Kết quả của quá trình này là các giá trị trong vector HOG cuối cùng thường rất nhỏ, nằm trong khoảng `[0, 0.2]` hoặc nhỏ hơn.

### 2. Đặc điểm của ảnh đầu vào

-   **Vùng ảnh không có cạnh (Textureless Regions):** HOG được thiết kế để nắm bắt hình dạng dựa trên sự phân bố của các cạnh (gradients). Nếu ảnh đầu vào của bạn có nhiều vùng lớn với màu sắc đồng nhất, không có sự thay đổi về cường độ (ví dụ: một mảng trời xanh, một bức tường phẳng), thì gradient tại các vùng đó sẽ gần như bằng 0. Do đó, các bin trong histogram HOG tương ứng với các vùng này cũng sẽ có giá trị bằng 0.
-   **Ảnh đã được tách nền:** Hệ thống của bạn sử dụng ảnh đã được tách nền. Điều này có nghĩa là phần nền của ảnh là một màu đồng nhất (thường là đen hoặc trắng). Toàn bộ vùng nền này sẽ có gradient bằng 0, đóng góp một lượng lớn giá trị 0 vào vector HOG cuối cùng.

### 3. Chuẩn hóa L2 cuối cùng

Sau khi vector HOG thô (đã qua chuẩn hóa block) được tạo ra, file `feature_extractor.py` của bạn lại áp dụng thêm một lớp **chuẩn hóa L2 trên toàn bộ vector HOG cuối cùng**.

```python
# trong FeatureExtractor.extract()
# ...
hog_features = self.hog_extractor.extract(processed_image)
normalized_hog = self._normalize(hog_features) # <-- Chuẩn hóa L2 lần nữa
```

Hành động này một lần nữa chia tất cả các phần tử của vector cho độ lớn của toàn bộ vector, làm cho các giá trị của nó càng trở nên nhỏ hơn. Nếu vector HOG ban đầu đã có nhiều giá trị nhỏ, việc chuẩn hóa một lần nữa sẽ đẩy chúng xuống gần hơn với 0.

### Kết luận

Việc giá trị HOG nhỏ hoặc bằng 0 **không nhất thiết là một lỗi**. Nó là kết quả tự nhiên của:
1.  **Chuẩn hóa Block:** Bước cốt lõi của HOG để chống lại sự thay đổi ánh sáng, và đây là nguyên nhân chính làm giảm độ lớn của các giá trị.
2.  **Vùng ảnh không có cấu trúc:** Các vùng nền hoặc các vùng phẳng trên đối tượng không có gradient, dẫn đến giá trị 0.
3.  **Chuẩn hóa L2 toàn cục:** Lớp chuẩn hóa cuối cùng tiếp tục làm giảm độ lớn của các giá trị trong vector.

Mặc dù các giá trị này nhỏ, chúng vẫn mang thông tin quan trọng về sự phân bố hướng của các cạnh. Miễn là có sự khác biệt tương đối giữa các giá trị (một số khác 0 và có ý nghĩa), thuật toán so sánh vẫn có thể hoạt động hiệu quả. Việc hiển thị các giá trị này có thể khó khăn vì chúng quá nhỏ, nhưng về mặt toán học, chúng vẫn có giá trị.
