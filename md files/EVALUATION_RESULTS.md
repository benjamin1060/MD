# Báo Cáo Đánh Giá Hệ Thống Tìm Kiếm Ảnh Động Vật

**Thời gian đánh giá:** 12/05/2026  
**Tổng số ảnh:** 865  
**Số loài:** 11 (camel, cow, elephant, giraffe, husky, lion, pig, rhino, sheep, tiger, zebra)  
**Phương pháp:** Leave-One-Out Cross-Validation

---

## 📊 KẾT QUẢ CHÍNH

### **1. HOG Features (Histogram of Oriented Gradients)**

#### Tóm tắt chung:
- **Mean Precision@5:** 0.4516 (45.16%)
- **Mean Recall@5:** 0.0235 (2.35%)
- **F1-Score@5:** 0.0447
- **Trung bình ảnh trùng:** 2.26/5

#### Chi tiết theo loài:

| Loài | Precision@5 | Recall@5 | Ảnh trùng | Số mẫu |
|------|------------|----------|----------|---------|
| **Tiger** | **0.9805** ✅ | 0.0326 | 4.90 | 123 |
| **Giraffe** | **0.6723** | 0.0143 | 3.36 | 188 |
| **Sheep** | 0.4720 | 0.0363 | 2.36 | 50 |
| Cow | 0.3525 | 0.0234 | 1.76 | 59 |
| Rhino | 0.3206 | 0.0125 | 1.60 | 63 |
| Husky | 0.2370 | 0.0224 | 1.19 | 54 |
| Elephant | 0.2329 | 0.0091 | 1.16 | 73 |
| Camel | 0.2318 | 0.0000 | 1.16 | 88 |
| Pig | 0.2192 | 0.0305 | 1.10 | 52 |
| Zebra | 0.1606 | 0.0124 | 0.80 | 66 |
| Lion | 0.1388 | 0.0140 | 0.69 | 49 |

#### Phân vị Precision@5:
- P10: 0.0000
- P25: 0.2000
- P50: 0.4000
- P75: 0.8000
- P90: 1.0000
- P95: 1.0000

#### Độ biến động:
- Precision Std: 0.3842
- Recall Std: 0.0208

---

### **2. Color Histogram (Mẫu Màu)**

#### Tóm tắt chung:
- **Mean Precision@5:** 0.3711 (37.11%)
- **Mean Recall@5:** 0.0197 (1.97%)
- **F1-Score@5:** 0.0374
- **Trung bình ảnh trùng:** 1.86/5

#### Chi tiết theo loài:

| Loài | Precision@5 | Recall@5 | Ảnh trùng | Số mẫu |
|------|------------|----------|----------|---------|
| **Tiger** | **0.8179** ✅ | 0.0335 | 4.09 | 123 |
| **Giraffe** | **0.5298** | 0.0142 | 2.65 | 188 |
| Sheep | 0.3560 | 0.0363 | 1.78 | 50 |
| Pig | 0.3115 | 0.0305 | 1.56 | 52 |
| Cow | 0.2712 | 0.0234 | 1.36 | 59 |
| Zebra | 0.2212 | 0.0170 | 1.11 | 66 |
| Husky | 0.2370 | 0.0224 | 1.19 | 54 |
| Elephant | 0.1315 | 0.0091 | 0.66 | 73 |
| Rhino | 0.1556 | 0.0125 | 0.78 | 63 |
| Lion | 0.1347 | 0.0140 | 0.67 | 49 |
| Camel | 0.1977 | 0.0114 | 0.99 | 88 |

#### Phân vị Precision@5:
- P10: 0.0000
- P25: 0.0000
- P50: 0.2000
- P75: 0.6000
- P90: 1.0000
- P95: 1.0000

#### Độ biến động:
- Precision Std: 0.3362
- Recall Std: 0.0188

---

## 🔍 PHÂN TÍCH VÀ NHẬN XÉT

### **So sánh hai phương pháp:**

| Chỉ số | HOG Features | Color Histogram | Kết luận |
|--------|-------------|-----------------|----------|
| Precision@5 | 0.4516 | 0.3711 | **HOG tốt hơn 21.7%** |
| Recall@5 | 0.0235 | 0.0197 | HOG tốt hơn 19.3% |
| F1-Score | 0.0447 | 0.0374 | HOG tốt hơn 19.5% |

### **Loài có hiệu suất tốt nhất:**

1. **Tiger** 🐯
   - Precision: 98.05% (HOG), 81.79% (Color)
   - Reason: Vằn tiger rất khác biệt so với loài khác

2. **Giraffe** 🦒
   - Precision: 67.23% (HOG), 52.98% (Color)
   - Reason: Hình dáng body độc đáo, dễ phân biệt

### **Loài có hiệu suất yếu:**

1. **Lion** 🦁 - Precision: 13.88% (HOG), 13.47% (Color)
   - Nguyên nhân: Có thể nhầm với các loài mèo khác

2. **Camel** - Precision: 23.18% (HOG), 19.77% (Color)
   - Nguyên nhân: Màu sắc tương tự các loài khác

### **Recall thấp (0.02):**

Recall thấp vì:
- K=5 quá nhỏ so với tổng số ảnh mỗi loài (40-188 ảnh)
- Công thức: Recall = match_count / (tổng loài - 1)
- Ví dụ Tiger: tối đa match = 5, tổng = 123 → Recall max = 5/122 ≈ 4%

---

## 💡 KHUYẾN NGHỊ

1. **HOG Features hiệu quả hơn** cho bài toán này - độ chính xác 45% so với 37%

2. **Cải thiện hiệu suất:**
   - Kết hợp HOG + Color Histogram (ensemble)
   - Sử dụng Deep Learning (CNN pre-trained models)
   - Tuning metric: thử cosine similarity thay vì L2 distance

3. **Tiger là best case** - có thể dùng làm test case hoặc baseline

4. **Loài yếu cần tập thêm** - Lion, Camel, Elephant

5. **Tăng k (top-k)** từ 5 lên 10-20 để cải thiện recall

---

## 📈 HƯỚNG PHÁT TRIỂN

- [ ] Test với cosine similarity metric
- [ ] Implement ensemble (HOG + Color + LBP)
- [ ] Thử Deep Learning (ResNet, VGG features)
- [ ] Data augmentation cho loài yếu
- [ ] Analyze false positives - loài nào bị nhầm với loài nào?

---

*Báo cáo được tạo bởi hệ thống đánh giá tự động*
