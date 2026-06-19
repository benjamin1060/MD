# Phân tích quá trình Vector hóa và Chuẩn hóa L2

Phần này đi sâu vào việc giải thích quá trình trích xuất và vector hóa cho từng thuộc tính, so sánh giữa lý thuyết trong `info.md` và mã nguồn thực tế, đồng thời làm rõ cách chuẩn hóa L2 được áp dụng.

### 1. Tiền xử lý ảnh (`standard_image.py`)

Trước khi trích xuất đặc trưng, mỗi ảnh (cả ảnh truy vấn và ảnh trong cơ sở dữ liệu) đều trải qua một bước chuẩn hóa trong `src/domain/standard_image.py`. Điều này đảm bảo tính nhất quán và so sánh "táo với táo".

**Các bước thực hiện trong code:**
1.  **`remove_background(image)`**: Sử dụng thư viện `rembg` để xóa nền khỏi ảnh.
2.  **`resize_image(image, width, height)`**: Thay đổi kích thước ảnh về một kích thước cố định (ví dụ: 256x256 pixels).
3.  **`convert_to_hsv(image)`**: Chuyển đổi không gian màu của ảnh từ BGR (mặc định của OpenCV) sang HSV.

**So sánh với lý thuyết:**
-   Lý thuyết trong `info.md` có đề cập "ảnh có cùng kích thước, vật trong ảnh có cùng tỉ lệ". Code đã thực hiện đúng việc đưa ảnh về cùng kích thước.
-   Việc chuyển sang hệ màu HSV cũng hoàn toàn khớp với lý thuyết đã nêu.

### 2. Chuẩn hóa L2 (`feature_extractor.py`)

**Câu hỏi:** *chuẩn hoá L2 như thế nào?*

**Trả lời:**
Trong file `src/domain/feature_extractor.py`, sau khi mỗi vector đặc trưng được trích xuất, nó sẽ được chuẩn hóa bằng L2 Normalization.

**Giải thích trên code:**
Hàm `_normalize(feature_vector)` thực hiện việc này. Về bản chất, nó tương đương với việc sử dụng `sklearn.preprocessing.normalize`.

```python
# from src/domain/feature_extractor.py
import numpy as np

def _normalize(feature_vector):
    # Tính norm L2 của vector (căn bậc hai của tổng bình phương các phần tử)
    norm = np.linalg.norm(feature_vector, ord=2)
    
    # Nếu norm bằng 0 (vector toàn số 0), trả về chính nó để tránh lỗi chia cho 0
    if norm == 0:
        return feature_vector
        
    # Chia mỗi phần tử của vector cho norm L2
    return feature_vector / norm
```

**Mục đích:**
-   **Đưa về cùng một "thang đo":** Các vector đặc trưng từ các phương pháp khác nhau có thể có độ lớn (magnitude) và dải giá trị rất khác nhau. Chuẩn hóa L2 biến đổi tất cả các vector thành các **vector đơn vị** (unit vectors), tức là các vector có độ dài bằng 1.
-   **Tập trung vào "hướng":** Sau khi chuẩn hóa, phép so sánh khoảng cách (như Euclidean) hoặc độ tương đồng cosine sẽ tập trung vào "hướng" của các vector trong không gian đặc trưng, thay vì bị ảnh hưởng bởi độ lớn của chúng. Điều này giúp so sánh sự tương đồng về "bản chất" của đặc trưng thay vì cường độ.

### 3. Quá trình Vector hóa các thuộc tính

**Câu hỏi:** *Quá trình Vector hoá của các thuộc tính diễn ra như thế nào? hãy giải thích chi tiết trên code của hệ thống.*

#### a. Color Histogram (`color_histogram.py`)

-   **Lý thuyết `info.md`:** Sử dụng 3 kênh H, S, V với số bins tương ứng là 8, 4, 4. Tổng cộng `8 * 4 * 4 = 128` chiều.
-   **Phân tích code (`src/domain/features/color_histogram.py`):**
    ```python
    # class ColorHistogramExtractor:
    def extract(self, image, bins=(8, 4, 4)):
        # ... (ảnh đã được chuyển sang HSV từ trước)
        hist = cv2.calcHist([image], [0, 1, 2], None, bins, [0, 180, 0, 256, 0, 256])
        # ...
        return hist
    ```
    -   Hàm `cv2.calcHist` được sử dụng để tính toán histogram 3D trên 3 kênh `[0, 1, 2]` (tức H, S, V).
    -   `bins=(8, 4, 4)` được truyền vào, hoàn toàn khớp với lý thuyết.
    -   Dải giá trị `[0, 180, 0, 256, 0, 256]` cũng khớp với dải giá trị của HSV trong OpenCV (H: 0-179, S: 0-255, V: 0-255).
-   **Kết luận:** **Hoàn toàn khớp.** Code triển khai đúng như lý thuyết mô tả. Vector đầu ra có kích thước 128.

#### b. Spatial Color Histogram (`color_histogram.py`)

-   **Lý thuyết `info.md`:** Chia ảnh làm 4 (2x2), tính histogram cho mỗi phần, sau đó ghép lại. `128 * 4 = 512` chiều.
-   **Phân tích code (`src/domain/features/color_histogram.py`):**
    ```python
    # class SpatialColorHistogramExtractor:
    def extract(self, image, bins=(8, 4, 4)):
        # ...
        for (x, y, window) in self._slide_window(image, ...):
            # ...
            features = self.color_histogram_extractor.extract(window, bins=bins)
            histograms.append(features)
        # ...
        return np.concatenate(histograms)
    ```
    -   Lớp `SpatialColorHistogramExtractor` sử dụng một cửa sổ trượt (`_slide_window`) để chia ảnh. Mặc định, nó chia ảnh thành 4 phần (2x2).
    -   Với mỗi phần (cửa sổ), nó gọi lại `ColorHistogramExtractor` để tính histogram 128 chiều.
    -   Cuối cùng, `np.concatenate` được dùng để nối 4 vector 128 chiều lại với nhau.
-   **Kết luận:** **Hoàn toàn khớp.** Code thực hiện đúng quy trình chia ảnh và ghép các histogram lại, tạo ra vector 512 chiều.

#### c. Color Moments (`color_moments.py`)

-   **Lý thuyết `info.md`:** Tính 3 moments (mean, std dev, skewness) cho mỗi kênh màu (H, S, V).
-   **Phân tích code (`src/domain/features/color_moments.py`):**
    ```python
    # class ColorMomentsExtractor:
    def extract(self, image):
        (h, s, v) = cv2.split(image)
        features = []
        for channel in (h, s, v):
            mean = np.mean(channel)
            std = np.std(channel)
            # Skewness được tính thủ công
            skew = np.mean( ( (channel - mean) / std ) ** 3 )
            features.extend([mean, std, skew])
        return np.array(features)
    ```
    -   Code tách 3 kênh H, S, V.
    -   Với mỗi kênh, nó tính `mean`, `std` (độ lệch chuẩn - moment bậc 2), và `skewness` (moment bậc 3).
    -   Các giá trị này được ghép vào một danh sách.
-   **Kết luận:** **Hoàn toàn khớp.** Code tính đúng 3 moments cho 3 kênh, tạo ra một vector 9 chiều (`3 moments * 3 kênh`).

#### d. HOG - Histogram of Oriented Gradients (`hog.py`)

-   **Lý thuyết `info.md`:** Mô tả quá trình tính gradient, chia cell, gộp block và chuẩn hóa. Có thắc mắc về số chiều `105 * 4 * 9 = 3780`.
-   **Phân tích code (`src/domain/features/hog.py`):**
    ```python
    # class HOGExtractor:
    def extract(self, image, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2)):
        # ... (chuyển ảnh sang grayscale)
        (H, hogImage) = feature.hog(gray, orientations=orientations,
                                    pixels_per_cell=pixels_per_cell,
                                    cells_per_block=cells_per_block,
                                    transform_sqrt=True, block_norm="L2-Hys",
                                    visualize=True)
        return H
    ```
    -   Code sử dụng hàm `hog` từ thư viện `skimage.feature`.
    -   Các tham số mặc định `orientations=9`, `pixels_per_cell=(8, 8)`, `cells_per_block=(2, 2)` là các giá trị rất phổ biến và khớp với lý thuyết (9 bins cho histogram hướng, cell 8x8, block 2x2).
    -   **Về số chiều:** Số chiều của HOG phụ thuộc vào kích thước ảnh đầu vào. Với ảnh 256x256, `pixels_per_cell=(8,8)`, `cells_per_block=(2,2)`:
        -   Số cell theo chiều ngang: `256 / 8 = 32`
        -   Số cell theo chiều dọc: `256 / 8 = 32`
        -   Số block theo chiều ngang: `32 - 1 = 31` (vì block 2x2 trượt qua các cell)
        -   Số block theo chiều dọc: `32 - 1 = 31`
        -   Tổng số block: `31 * 31 = 961`
        -   Số chiều vector: `961 (blocks) * 2x2 (cells/block) * 9 (orientations) = 34596`.
    -   Con số `3780` trong `info.md` có thể đến từ một kích thước ảnh đầu vào khác (ví dụ: 64x128) hoặc một cấu hình HOG khác. Tuy nhiên, cách tính trong code là chuẩn.
-   **Kết luận:** **Về cơ bản là khớp.** Code sử dụng thư viện chuẩn với các tham số hợp lý. Sự khác biệt về số chiều là do kích thước ảnh đầu vào cụ thể, không phải do sai sót trong logic.

#### e. Hu Moments (`hu.py`)

-   **Lý thuyết `info.md`:** Chuyển ảnh đen trắng, tính 7 moments bất biến với phép quay, co giãn.
-   **Phân tích code (`src/domain/features/hu.py`):**
    ```python
    # class HuMomentsExtractor:
    def extract(self, image):
        # ... (chuyển ảnh sang grayscale)
        moments = cv2.moments(gray)
        huMoments = cv2.HuMoments(moments)
        # Log scale để giảm dải giá trị
        huMoments = -1 * np.sign(huMoments) * np.log10(np.abs(huMoments))
        return huMoments.flatten()
    ```
    -   Code chuyển ảnh sang ảnh xám.
    -   Sử dụng `cv2.moments` để tính các moment không gian, sau đó `cv2.HuMoments` để tính 7 Hu moments từ đó.
    -   **Điểm khác biệt:** Code có thêm một bước biến đổi log (`np.log10`). Đây là một kỹ thuật phổ biến để xử lý các giá trị Hu moments vì chúng có thể có dải giá trị rất lớn. Việc lấy log giúp ổn định các giá trị và làm cho chúng phù hợp hơn cho các thuật toán đo khoảng cách.
-   **Kết luận:** **Khớp về cơ bản, có cải tiến.** Code thực hiện đúng quy trình tính Hu moments và có thêm bước biến đổi log để cải thiện chất lượng của vector đặc trưng. Vector đầu ra có 7 chiều.

#### f. LBP - Local Binary Pattern (`lbp.py`)

-   **Lý thuyết `info.md`:** So sánh pixel trung tâm với 8 láng giềng, tạo chuỗi nhị phân. Đề cập đến `uniform_lbp` và vector 10 chiều.
-   **Phân tích code (`src/domain/features/lbp.py`):**
    ```python
    # class LBPPExtractor:
    def extract(self, image, num_points=24, radius=8):
        # ... (chuyển ảnh sang grayscale)
        lbp = feature.local_binary_pattern(gray, num_points, radius, method="uniform")
        (hist, _) = np.histogram(lbp.ravel(), bins=np.arange(0, num_points + 3), range=(0, num_points + 2))
        # ...
        return hist
    ```
    -   Code sử dụng `local_binary_pattern` từ `skimage.feature` với `method="uniform"`, hoàn toàn khớp với lý thuyết.
    -   **Điểm khác biệt:**
        -   Tham số `num_points=24`, `radius=8` được sử dụng thay vì 8 điểm láng giềng ngay cạnh. Điều này có nghĩa là nó so sánh pixel trung tâm với 24 pixel trên một vòng tròn bán kính 8. Đây là một biến thể của LBP, giúp nắm bắt các cấu trúc ở các quy mô khác nhau.
        -   Số chiều của histogram sẽ là `num_points + 2 = 26`. Con số 10 chiều trong `info.md` có thể đến từ việc sử dụng `num_points=8`.
-   **Kết luận:** **Khớp về phương pháp, khác về tham số.** Code sử dụng đúng phương pháp LBP uniform nhưng với các tham số khác (24 điểm, bán kính 8) so với mô tả (8 điểm). Điều này không sai, mà là một lựa chọn thiết kế khác để có thể nắm bắt đặc trưng tốt hơn. Vector đầu ra có 26 chiều.
