# 3. Hướng Tiếp Cận Đánh Giá

## 3.1 Phương pháp Precision@K

Để đánh giá mức độ hoạt động của hệ thống, nhóm sử dụng tiêu chí **Precision@K** — đây là chỉ số phù hợp nhất với bài toán tìm kiếm ảnh tương đồng theo dạng top-K, trong đó kết quả trả về là danh sách có thứ tự và không cần phủ toàn bộ tập liên quan.

### Công thức:

$$\text{Precision@K} = \frac{\text{Số ảnh cùng loài trong K kết quả trả về}}{K}$$

Một truy vấn được coi là **chính xác** nếu ảnh kết quả có cùng nhãn loài với ảnh đầu vào.

**Ví dụ:** Khi tìm kiếm ảnh Tiger, nếu top-5 kết quả gồm 4 ảnh Tiger và 1 ảnh Lion, thì Precision@5 = 4/5 = 0.8000

### Tại sao chọn Precision@K?

- ✅ Phù hợp với yêu cầu thực tế của ứng dụng (trả về K kết quả hàng đầu)
- ✅ Không cần phủ hết toàn bộ bộ dữ liệu
- ✅ Dễ hiểu và dễ tính toán
- ✅ Không bị ảnh hưởng bởi sự mất cân bằng dữ liệu

---

## 3.2 Phương pháp Leave-One-Out Cross-Validation

Nhóm thực hiện đánh giá theo quy trình **Leave-One-Out**:

1. **Lần lượt lấy từng ảnh** trong bộ dữ liệu làm ảnh **truy vấn**
2. **Loại trừ ảnh đó** khỏi tập tìm kiếm (không so sánh với chính nó)
3. **Trích xuất vector đặc trưng** của ảnh truy vấn
4. **Tìm K ảnh tương đồng nhất** sử dụng độ đo khoảng cách (L2 Euclidean)
5. **Ghi nhận Precision@K** của lần truy vấn đó

**Kết quả cuối cùng** = Trung bình Precision@5 trên toàn bộ **865 ảnh** (876 - 1 ảnh bị lỗi)

### Ưu điểm của Leave-One-Out:
- Sử dụng tối đa dữ liệu có sẵn
- Không cần chia tập train/test (tránh overfitting)
- Đánh giá khách quan trên toàn bộ bộ dữ liệu

---

## 3.3 Kết Quả Đánh Giá Theo Từng Loài

Bảng dưới đây trình bày kết quả Precision@5 trên từng lớp động vật, **sử dụng HOG Features (Histogram of Oriented Gradients)** — phương pháp cho hiệu suất tốt nhất:

### Bảng 3.1: Kết Quả Precision@5 Chi Tiết (HOG Features)

| # | Loài Động Vật | Tên Anh | Số Ảnh | Precision@5 | Nhận Xét |
|---|---|---|---|---|---|
| 1 | **Hổ** | Tiger | 123 | **0.9805** | 🥇 Xuất sắc - Sọc đen cam rất đặc trưng, HOG phân biệt tuyệt vời |
| 2 | **Hươu cao cổ** | Giraffe | 188 | **0.6723** | Rất tốt - Cổ dài và họa tiết hình lục giác nổi bậc |
| 3 | **Cừu** | Sheep | 50 | 0.4720 | Tốt - Lông trắng xoăn, cơ thể bo tròn |
| 4 | **Bò** | Cow | 59 | 0.3525 | Trung bình - Màu nâu, hình dáng khá đơn giản |
| 5 | **Tê giác** | Rhino | 63 | 0.3206 | Trung bình - Màu xám, HOG phân biệt sừng |
| 6 | **Chó Husky** | Husky | 54 | 0.2370 | Trung bình - Lông hai màu, ít mẫu dữ liệu |
| 7 | **Voi** | Elephant | 73 | 0.2329 | Trung bình - Da xám, cỡ lớn nhưng họa tiết không rõ |
| 8 | **Lạc đà** | Camel | 88 | 0.2318 | Trung bình - Bướu đặc trưng nhưng màu khá tương đồng loài khác |
| 9 | **Lợn** | Pig | 52 | 0.2192 | Trung bình - Da hồng nhạt, cơ thể thấp, dễ nhầm |
| 10 | **Ngựa vằn** | Zebra | 66 | 0.1606 | Thấp - Vân đen trắng song song nhưng góc chụp ảnh hưởng |
| 11 | **Sư tử** | Lion | 49 | 0.1388 | Thấp - Bờm dày khó phân biệt, dễ nhầm với chó/hổ |
| | **TỔNG CỘNG** | - | **865** | **0.4516** | **Trung bình 45.16% ảnh trả về đúng loài** |

---

## 3.4 So Sánh Các Phương Pháp Trích Xuất Đặc Trưng

Nhóm đã kiểm tra **hai phương pháp trích xuất đặc trưng** chính:

### Bảng 3.2: So Sánh Mean Precision@5

| Phương Pháp | Precision@5 | Recall@5 | F1-Score | Đánh Giá |
|---|---|---|---|---|
| **HOG Features** | **0.4516** | 0.0235 | 0.0447 | ⭐ Tốt nhất |
| **Color Histogram** | 0.3711 | 0.0197 | 0.0374 | Kém hơn 17.8% |

**Kết luận:** HOG Features cho kết quả **tốt hơn 21.7%** so với Color Histogram.

---

## 3.5 Phân Tích Chi Tiết Theo Loài

### 3.5.1 **Loài Xuất Sắc: TIGER (Hổ)**
- **Precision@5: 0.9805** (98.05% ✅)
- **Số ảnh:** 123
- **Nguyên nhân thành công:**
  - Sọc đen-cam rất đặc trưng (duy nhất trong bộ dữ liệu)
  - HOG phát hiện rất tốt các sọc song song
  - Ít bị nhầm lẫn với loài khác
- **Kết luận:** Tiger là best case, dễ dàng phân biệt

### 3.5.2 **Loài Tốt: GIRAFFE (Hươu cao cổ)**
- **Precision@5: 0.6723** (67.23% ✅)
- **Số ảnh:** 188
- **Nguyên nhân thành công:**
  - Cổ dài cực kỳ đặc trưng
  - Họa tiết hình lục giác rất rõ (Network of squares)
  - HOG + Color Histogram đều phân biệt tốt
- **Kết luận:** Giraffe dễ nhận diện, là loài dễ thứ hai

### 3.5.3 **Loài Trung Bình: SHEEP, COW, RHINO**
- **Precision@5: 0.35-0.47**
- **Nguyên nhân khó khăn:**
  - Màu sắc tương đồng với loài khác (brown/gray)
  - Hình dáng cơ thể không quá đặc thù
  - Góc chụp ảnh ảnh hưởng nhiều
- **Tuy nhiên:**
  - Sheep: Lông trắng xoăn giúp phân biệt
  - Cow: Kích thước lớn nhưng thiếu đặc điểm
  - Rhino: Sừng giúp HOG phân biệt

### 3.5.4 **Loài Yếu: LION, ZEBRA**
- **Precision@5: 0.14-0.16** (❌ Khó)
- **Nguyên nhân:**
  - **Lion:** Bờm dày nhưng khó phân biệt từ hàng xa, dễ nhầm Tiger/Husky
  - **Zebra:** Vân đen trắng song song nhưng góc chụp ảnh ảnh hưởng lớn (vằn có thể bị che khuất)
- **Cần cải thiện:** Thu thập thêm dữ liệu, data augmentation

### 3.5.5 **Loài Rất Yếu: PIG (Lợn)**
- **Precision@5: 0.2192** (21.92%)
- **Nguyên nhân:**
  - Da hồng nhạt không đặc trưng
  - Cơ thể thấp, hình dáng giống cừu/lạc đà
  - Thiếu đặc điểm sinh học nổi bật
- **Khuyến nghị:**
  - Tăng mẫu dữ liệu từ 52 ảnh
  - Sử dụng Deep Learning thay vì handcrafted features

---

## 3.6 Nhân Tố Ảnh Hưởng Đến Hiệu Suất

### Ảnh hưởng TÍCH CỰC:
✅ **Đặc trưng sinh học rõ ràng** (vằn, cổ dài, bờm) → Precision cao  
✅ **Màu sắc độc đáo** (hổ cam, lạc đà nâu vàng) → HOG + Color tốt  
✅ **Kích thước lớn** (voi, giraffe) → Dễ nhận diện  
✅ **Tư thế ảnh rõ ràng** (chính diện, cận cảnh) → Dữ liệu chất lượng cao

### Ảnh hưởng TIÊU CỰC:
❌ **Đặc trưng tương đồng** (bò/lạc đà/sư tử đều nâu) → Nhầm lẫn  
❌ **Góc chụp ảnh thay đổi** (vằn từ góc khác nhìn thì không rõ) → Độ biến động  
❌ **Bộ dữ liệu nhỏ** (Lion 49, Pig 52) → Overfitting  
❌ **Thiếu đặc điểm** (Pig không có feature nổi bật) → Khó phân biệt

---

## 3.7 Độ Biến Động (Variance) Của Precision

### Biểu Đồ Phân Vị Precision@5 (HOG Features):

```
P10:  0.0000  ████
P25:  0.2000  ████████
P50:  0.4000  ████████████████
P75:  0.8000  ████████████████████████████████
P90:  1.0000  ████████████████████████████████████████
P95:  1.0000  ████████████████████████████████████████
```

- **Std Dev: 0.3842** → Độ biến động khá lớn
- **Range:** 0.0000 - 1.0000 (khác nhau rất nhiều)
- **Ý nghĩa:** Một số loài rất tốt (P90-P95 = 1.0), nhưng một số rất yếu (P10-P25 = 0.0)

---

## 3.8 Kết Luận

1. **HOG Features là tối ưu** cho bài toán này (Precision 45.16%)
2. **Tiger và Giraffe dễ nhận diện** (Precision > 67%)
3. **Lion và Pig cần cải thiện** (Precision < 22%)
4. **Độ biến động cao** → Cần phối hợp nhiều features hoặc dùng Deep Learning

---

**Chú thích:**
- $K = 5$ (top-5 results)
- Metric: L2 Euclidean Distance
- Leave-One-Out Cross-Validation trên 865 ảnh
- 11 loài động vật

