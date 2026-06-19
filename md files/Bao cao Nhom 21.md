**HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG**

**KHOA CÔNG NGHỆ THÔNG TIN 1**

**![](data:image/png;base64...)**

**BÁO CÁO BÀI TẬP LỚN HỆ CƠ SỞ
DỮ LIỆU ĐA PHƯƠNG TIỆN**

**Đề tài: Xây dựng hệ cơ sở dữ liệu lưu trữ và tìm kiếm video**

**Giảng viên hướng dẫn: TS. Nguyễn Đình Hóa**

**Nhóm học phần: Nhóm 01**

**Sinh viên Mã sinh viên**

**Nguyễn Quốc Dương B22DCCN167**

**Nguyễn Thái Sơn B22DCCN696**

**Nguyễn Sơn Tùng B22DCCN768**

**Hà Nội, tháng 5 năm 2026**

**Lời nói đầu**

Lời đầu tiên, nhóm chúng em xin được gửi lời cảm ơn chân thành và sâu sắc nhất tới các thầy cô giáo của Học viện đã tận tình giảng dạy, truyền đạt những kiến thức và kinh nghiệm quý báu trong suốt quá trình học tập. Những kiến thức đó là nền tảng quan trọng giúp chúng em thực hiện bài tập lớn này.

Nhóm chúng em xin gửi lời cảm ơn sâu sắc đến thầy Nguyễn Đình Hóa - giảng viên môn Hệ cơ sở dữ liệu đa phương tiện, đã tận tình hướng dẫn, chỉ bảo và hỗ trợ chúng em trong suốt quá trình thực hiện bài tập lớn. Những góp ý và định hướng của thầy là cơ sở quan trọng giúp nhóm hoàn thành bài tập này.

Với những kiến thức được học cùng với sự hướng dẫn của thầy, nhóm chúng em đã cố gắng hoàn thành bài tập lớn này. Tuy nhiên, do không thể tránh khỏi những hạn chế về thời gian và kinh nghiệm, báo cáo khó tránh khỏi những thiếu sót. Nhóm rất mong nhận được sự góp ý từ thầy để có thể hoàn thiện hơn.

Trân trọng cảm ơn!

Mục lục

[1 Giới thiệu đề bài 6](#_Toc228829753)

[1.1 Phát biểu bài toán 6](#_Toc228829754)

[1.2 Hướng tiếp cận 6](#_Toc228829755)

[2 Bộ dữ liệu video 6](#_Toc228829756)

[2.1 Mô tả bộ dữ liệu 6](#_Toc228829757)

[2.2 Danh sách các loài động vật & đặc điểm 6](#_Toc228829758)

[3 Sơ đồ khối tổng quát và quy trình thực hiện 10](#_Toc228829759)

[3.1 Sơ đồ khối tổng quát 10](#_Toc228829760)

[3.2 Quy trình thực hiện 10](#_Toc228829761)

[3.2.1 Xây dựng cơ sở dữ liệu 10](#_Toc228829767)

[3.2.2 Truy vấn 11](#_Toc228829768)

[4 Quy trình trích rút khung hình đại diện 11](#_Toc228829771)

[4.1 Trích xuất khung hình đại diện (representative-frames) 11](#_Toc228829772)

[4.1.1 Vấn đề đặt ra 11](#_Toc228829775)

[4.1.2 Thuật toán Avg-Histogram Anchor 12](#_Toc228829776)

[4.2 Tách nền từ r-frames 14](#_Toc228829777)

[4.3 Chuẩn hóa trên ảnh sau được tách nền 15](#_Toc228829778)

[5 Quy trình trích rút đặc trưng 16](#_Toc228829779)

[5.1 Tổng quan các vector đặc trưng được chọn 16](#_Toc228829780)

[5.2 Đặc trưng về màu sắc 16](#_Toc228829781)

[5.2.1 Color moments 16](#_Toc228829785)

[5.2.2 HSV histogram 21](#_Toc228829786)

[5.3 Đặc trưng về texture 24](#_Toc228829787)

[5.3.1 Lý thuyết về Local Binary Pattern 24](#_Toc228829789)

[5.3.2 Sử dụng LBP được cải tiến: Uniform LBP 25](#_Toc228829790)

[5.4 Đặc trưng về hình dạng 26](#_Toc228829791)

[5.4.1 Hu Moments 26](#_Toc228829793)

[5.4.2 HOG Features 30](#_Toc228829794)

[5.5 Chuẩn hóa các giá trị đặc trưng 34](#_Toc228829795)

[6 Xây dựng cơ sở dữ liệu và hệ thống tìm kiếm 35](#_Toc228829796)

[6.1 Lưu trữ CSDL đặc trưng 35](#_Toc228829797)

[6.1.1 Kho đặc trưng dạng tệp nén (video\_feature\_store.npz) 35](#_Toc228829800)

[6.1.2 Cơ sở dữ liệu vector ChromaDB 36](#_Toc228829801)

[6.1.3 Các model artifact 36](#_Toc228829802)

[6.1.4 Quy trình xây dựng index (build\_chroma\_index.py) 36](#_Toc228829803)

[6.2 Cơ chế tìm kiếm và đo độ tương đồng 37](#_Toc228829804)

[6.3 Multi-Frame Video Ranking 38](#_Toc228829805)

[7 Demo 38](#_Toc228829806)

[7.1 Demo 38](#_Toc228829807)

[7.1.1 Giao diện ứng dụng 38](#_Toc228829810)

[7.1.2 Kết quả truy vấn 39](#_Toc228829811)

[7.2 Đánh giá kết quả đạt được 41](#_Toc228829812)

[7.2.1 Những điểm đạt được 41](#_Toc228829814)

[7.2.2 Hướng cải thiện đề xuất 41](#_Toc228829815)

**Danh mục bảng biểu**

[Bảng 1: Mô tả các loài động vật & đặc trưng của chúng 5](#_Toc228829674)

[Bảng 2: Tổng quan các đặc trưng được chọn 15](#_Toc228829675)

[Bảng 3: Cấu hình HSV histogram 20](#_Toc228829676)

**Danh mục hình ảnh**

[Hình 1: Video gấu trúc 8](#_Toc228907262)

[Hình 2: Video về hổ 8](#_Toc228907263)

[Hình 3: Video về giẻ cùi xanh lam 8](#_Toc228907264)

[Hình 4: Video về vẹt 9](#_Toc228907265)

[Hình 5: Video gấu 9](#_Toc228907266)

[Hình 6: Video nhím 9](#_Toc228907267)

[Hình 7: Video báo 10](#_Toc228907268)

[Hình 8: Video hươu cao cổ 10](#_Toc228907269)

[Hình 9: Video chuột túi 10](#_Toc228907270)

[Hình 10: Video voi 11](#_Toc228907271)

[Hình 11: Sơ đồ khối tổng quát của hệ thống 11](#_Toc228907272)

[Hình 12: Hai r-frames trích được từ video tiger22.mp4 14](#_Toc228907273)

[Hình 13: Video panda22.mp4 có tập ứng viên C rỗng, fallback dùng frame có histogram gần histogram trung bình nhất 14](#_Toc228907274)

[Hình 14: Video jay3.jpg lựa chọn frame 0 làm r-frame 15](#_Toc228907275)

[Hình 15: 2 r-frames của tiger22.mp4 sau khi được tách background và chuẩn hóa kích thước. 16](#_Toc228907276)

[Hình 16: Quy trình trích rút Color moments 17](#_Toc228907277)

[Hình 17: R-frame đại diện của video jay12.mp4 19](#_Toc228907278)

[Hình 18: Color moments của r\_frame\_bluejay\_jay12\_f00.png 20](#_Toc228907279)

[Hình 19: R-frame của panda12.mp4 20](#_Toc228907280)

[Hình 20: Color moments của r\_frame\_panda\_panda12\_f01.png 20](#_Toc228907281)

[Hình 21: R-frame của tiger10.mp4 21](#_Toc228907282)

[Hình 22: Color moments của r\_frame\_tiger\_tiger10\_f00.png 21](#_Toc228907283)

[Hình 23: Áp dụng kỹ thuật giảm chiều t-SNE để trực quan hóa Color moments 22](#_Toc228907284)

[Hình 24: Quy trình trích rút HSV histogram 22](#_Toc228907285)

[Hình 25: R-frame của jay12.mp4 23](#_Toc228907286)

[Hình 26: HSV histogram của ảnh trên 24](#_Toc228907287)

[Hình 27: Áp dụng t-SNE để trực quan hóa HSV histogram 24](#_Toc228907288)

[Hình 28: Minh họa LBP 25](#_Toc228907289)

[Hình 29: Quy trình trích rút đặc trưng Uniform LBP 26](#_Toc228907290)

[Hình 30: Trực quan hóa đặc trưng LBP 27](#_Toc228907291)

[Hình 31: ULBP tổng hợp của leopard, porcupine, tiger, panda 27](#_Toc228907292)

[Hình 32: Quy trình trích rút Hu moments 27](#_Toc228907293)

[Hình 33: Quy trình trích rút HOG 31](#_Toc228907294)

[Hình 34: HOG feature của giraffe50 33](#_Toc228907295)

[Hình 35: HOG của elephant60 33](#_Toc228907296)

[Hình 36: HOG của kangaroo9 34](#_Toc228907297)

[Hình 37: HOG của jay13 34](#_Toc228907298)

[Hình 38: HOG của leo56 35](#_Toc228907299)

[Hình 39: Thông tin được lưu 37](#_Toc228907300)

[Hình 40: Quá trình truy vấn ảnh 39](#_Toc228907301)

# Giới thiệu đề bài

## Phát biểu bài toán

Đề bài yêu cầu xây dựng hệ thống cơ sở dữ liệu (CSDL) cho phép lưu trữ và tìm kiếm video dựa trên nội dung hình ảnh (Content-Based Video Retrieval - CBVR). Cụ thể:

* Thu thập ít nhất 500 file video cùng chủ đề, độ dài tối thiểu 10 giây.
* Xây dựng quy trình trích rút đặc trưng tự động để mô tả nội dung từng video.
* Xây dựng hệ thống tìm kiếm: đầu vào là một ảnh tĩnh, đầu ra là 5 video liên quan nhất, xếp theo thứ tự giảm dần về độ tương đồng.

## Hướng tiếp cận

Nhóm chọn hướng tiếp cận là Content-Based Image Retrieval (CBIR) kết hợp với phân tích video theo quy trình:

1. Trích khung đại diện từ video.
2. Tách nền
3. Trích rút đặc trưng đa chiều.
4. Xây dựng CSDL đặc trưng.
5. Tìm kiếm bằng độ đo tương đồng giữa đặc trưng của ảnh và đặc trưng từ khung đại diện của video.

Ưu điểm của hướng tiếp cận này là không cần nhãn (unsupervised), hoạt động tốt với cả ảnh truy vấn có hoặc không có trong cơ sở dữ liệu.

# Bộ dữ liệu video

## Mô tả bộ dữ liệu

Bộ dữ liệu gồm hơn 500 file video MP4 với chủ đề động vật hoang dã, được thu thập từ nhiều nguồn trực tuyến (YouTube, Pexels, Pixabay, Shutterstock). Mỗi video có độ dài khoảng 10 giây, được tổ chức theo thư mục loài động vật.

* Định dạng: MP4.
* FPS: 24-60 fps.
* Tổ chức thư mục: video/{tên\_loài}/{tên\_video}.mp4

## Danh sách các loài động vật & đặc điểm

Bảng : Mô tả các loài động vật & đặc trưng của chúng

| **Loài động vật** | **Đặc điểm ngoại hình** | **Góc quay** |
| --- | --- | --- |
| Panda (Gấu trúc) | Đầu tròn, hai mảng lông đen quanh mắt, tai đen, mũi đen, phần còn lại trắng.  ![](data:image/png;base64...)  Hình : Video gấu trúc | Portrait (chính diện) |
| Tiger (Hổ) | Đầu to, sọc đen trên nền cam. Portrait có bố cục sọc đen đối xứng qua mặt, tạo texture sọc đặc trưng.  ![](data:image/png;base64...)  Hình : Video về hổ | Portrait |
| Blue jay (Giẻ cùi xanh lam) | Lông xanh lam sáng, cánh và đuôi có vệt đen & trắng. Texture lông vũ mịn.  ![](data:image/png;base64...)  Hình : Video về giẻ cùi xanh lam | Side profile (góc quay nghiêng) |
| Budgie (Vẹt yến) | Chim nhỏ, lông xanh lá/vàng, đầu có đốm vàng, đốm đen nhỏ. Texture lông mịn.  ![](data:image/png;base64...)  Hình : Video về vẹt | Side profile/Portrait |
| Bear (Gấu nâu) | Lông nâu/đen đậm, thân to  ![](data:image/png;base64...)  Hình : Video gấu | Side profile |
| Porcupine (Nhím) | Thân tròn phủ gai nhọn dài, màu nâu đen xen trắng. Texture gai.  ![](data:image/png;base64...)  Hình : Video nhím | Side profile |
| Leopard (Báo hoa mai) | Thân hình thon gọn, chân dài. Lông vàng cam với các đốm đen nhỏ. Texture đốm. Đầu nhỏ, tai tròn.  ![](data:image/png;base64...)  Hình : Video báo | Side profile |
| Giraffe (Hươu cao cổ) | Cổ rất dài, chân cao, thân có các mảng đốm lớn màu nâu cam viền trắng.  ![](data:image/png;base64...)  Hình : Video hươu cao cổ | Side profile |
| Kangaroo (Chuột túi) | Thân hình đặc trưng: đứng bằng hai chân sau, đuôi to dài, túi bụng. Đầu nhỏ, tai dài. Lông xám nâu, texture mịn.  ![](data:image/png;base64...)  Hình : Video chuột túi | Side profile |
| Elephant (Voi) | Thân khổng lồ, vòi dài cong, tai to hình quạt, chân cột. Da nhăn nheo texture thô. Màu xám xỉn.  ![](data:image/png;base64...)  Hình : Video voi | Side profile |

# Sơ đồ khối tổng quát và quy trình thực hiện

## Sơ đồ khối tổng quát

![](data:image/jpeg;base64...)

Hình : Sơ đồ khối tổng quát của hệ thống

## Quy trình thực hiện

### Xây dựng cơ sở dữ liệu

1. Sưu tập videos.
2. Với mỗi video: trích một hoặc nhiều r-frame bằng thuật toán Avg-Histogram Anchor.
3. Tách nền bằng rembg U²-Net (deep learning), trả về r-frame chỉ chứa object là các con vật.
4. Resize các ảnh về độ phân giải 512×512 pixel.
5. Trích 3 nhóm đặc trưng: Color (Color Moments, HSV histogram), Texture (Uniform LBP), Shape (Hu Moments, HOG).
6. Chuẩn hóa các vector đặc trưng bằng Robust Scaler.
7. Lưu các vector đặc trưng vào trong ChromaDB.

### Truy vấn

1. Nhận ảnh đầu vào (JPEG).
2. Tách nền bằng U²-Net.
3. Chuẩn hóa độ phân giản 512×512 pixel.
4. Trích 3 nhóm đặc trưng: Color, Texture, Shape.
5. Chuẩn hóa các vector đặc trưng bằng Robust Scaler.
6. Tính similarity với từng r-frame trong CSDL: kết hợp Chi-Squared (cho HSV histogram) + L2 (các nhóm còn lại) theo trọng số.
7. Nhóm các r-frame theo video gốc, lấy similarity cao nhất cho các r-frames của từng video.
8. Sắp xếp giảm dần, trả về top-5 video.

# Quy trình trích rút khung hình đại diện

## Trích xuất khung hình đại diện (representative-frames)

### Vấn đề đặt ra

Các video được sưu tầm thuộc loại one-shot video. Trên lý thuyết, các chiến lược trích rút r-frame cho one shot video như sau:

1. Chỉ chọn một r-frame duy nhất cho toàn bộ video (dựa trên tiêu chí là khung hình đầu tiên, khung hình trung bình, biểu đồ màu trung bình).

2. Chọn r-frames dựa trên thời lượng (length-based).

3. Chia video thành các subshot (đoạn nhỏ) dựa trên nội dung.

4. Trích xuất linh hoạt dựa trên ngưỡng khác biệt nội dung: Phương pháp này kết hợp việc chọn số lượng và cách chọn r-frame vào chung một quy trình động:

* R-frame được chọn theo tiêu chí cụ thể.
* Quét các khung hình tiếp theo và so sánh độ khác biệt với r-frame trước đó. Nếu khoảng cách lớn hơn một ngưỡng được định nghĩa sẵn, ta thêm được r-frame mới.

Do mỗi video là one shot, sự thay đổi nội dung chủ yếu đến từ chuyển động của vật thể hoặc góc máy. Chiến lược dựa trên length-based gây dư thừa dữ liệu, trong khi đó chiến lược dựa trên sub-shot dễ bị ảnh hưởng bởi nhiễu do rung lắc camera.

Ta sử dụng phương pháp hybrid gi ữa chiến lược 4 và 1: sử dụng ngưỡng khác biệt dựa trên color histogram (Avg-Histogram Anchor).

### Thuật toán Avg-Histogram Anchor

*Bước 1: Thu thập histogram.*

Tập khung hình video: với N là tổng số khung hình.

Có là histogram không gian màu HSV được chuẩn hóa của khung hình .

*Bước 2: Tính*

Lấy trung bình tất cả histogram, là vector đại diện ngữ nghĩa tổng thể của video.

*Bước 3: Khởi tạo và kiểm định*

Tính khoảng cách của HSV histogram của : với .

với là khoảng cách Chi-squared.

Tính khoảng cách toàn cục:

Nếu thì được thêm vào tập ứng viên .

*Bước 4: Phát hiện các vùng thay đổi*

được khởi tạo là frame đại diện mới nhất (last key frame).

Duyệt qua các khung hình từ đến . Nếu khoảng cách so với last key frame vượt ngưỡng :

thì ta trích chọn từ cửa sổ cục bộ: :

1. Tìm khung hình gần với nhất:
2. Cập nhật tập ứng viên: .
3. Cập nhật:

*Bước 5: Tối ưu hóa số lượng (Ranking & Selection)*

Lấy tối đa khung hình chất lượng nhất:

1. Các ứng viên trong được xếp hạng dựa trên độ tương đồng với (khoảng cách càng nhỏ rank càng cao).
2. Chọn ứng viên có rank cao nhất.

*Nếu sau khi duyệt qua N frame mà tập ứng viên rỗng:*

Chọn khung khung có histogram gần với nhất:

Kết quả:

![](data:image/png;base64...)

Hình : Hai r-frames trích được từ video tiger22.mp4

![](data:image/png;base64...)

Hình : Video panda22.mp4 có tập ứng viên C rỗng, fallback dùng frame có histogram gần histogram trung bình nhất

![](data:image/png;base64...)

Hình : Video jay3.jpg lựa chọn frame 0 làm r-frame

## Tách nền từ r-frames

Phương pháp: Sử dụng thư viện rembg, dựa trên mô hình U²-Net (deep learning) được huấn luyện sẵn để phân đoạn foreground.

Quy trình:

* Chuyển ảnh BGR → RGB → đưa vào rembg → nhận RGBA (alpha là mặt nạ đánh dấu object).
* Kiểm tra độ phú: nếu dưới 1% pixel có alpha > 0 (tức các pixel chứa object) thì mask lỗi.
* Fallback: tăng contrast bằng CLAHE (Contrast Limited Adaptive Histogram Equalization) và chạy lại rembg.
* Nếu vẫn thất bại đánh dấu is\_valid=False, bỏ qua ảnh này trong CSDL.

Ý nghĩa: Loại bỏ nền giúp đặc trưng tập trung vào đối tượng chính, tránh nhiễu từ background (cỏ, nước, cây). Đặc biệt quan trọng cho Color features và Shape features.

![](data:image/png;base64...)

Hình : 2 r-frames của tiger22.mp4 sau khi được tách background và chuẩn hóa kích thước.

## Chuẩn hóa trên ảnh sau được tách nền

Sau khi tách nền, cần chuẩn hóa lại trước khi trích đặc trưng vì các video có độ phân giải và ratio khác nhau, dân đến các r-frame cũng có độ phân giải và ratio khác nhau:

* Tìm bounding box của mask alpha (vùng chứa object).
* Thêm padding 10% quanh bounding box để tránh crop quá sát.
* Resize ROI về 512×512 giữ aspect ratio, pad viền trong suốt (có alpha=0).

Cách này giúp rembg không bị nhiễu bởi letterbox padding, và đặc trưng được trích trên ROI thực của vật thể.

# Quy trình trích rút đặc trưng

## Tổng quan các vector đặc trưng được chọn

Bảng : Tổng quan các đặc trưng được chọn

| **Loại đặc trưng** | **Số chiều** | **Phương pháp** | **Chuẩn hóa** | **Khoảng cách** | **Giá trị thông tin** |
| --- | --- | --- | --- | --- | --- |
| Color Moments | 9D | Circular mean, std, skewness (H); mean, std, skewness (S,V) | RobustScaler | L2 | Màu chủ đạo & phân bố sáng của đối tượng |
| Quantized HSV Histogram | 192D (12×4×4) | Histogram 3D trong không gian HSV có mặt nạ | L1-normalize |  | Phổ màu toàn cục, bất biến với góc chụp nhỏ |
| Uniform LBP (uLBP) | 56D | LBP P=8, R=1 trên kênh V, 56 uniform patterns | L1-normalize | L2 | Kết cấu bề mặt lông/da của động vật |
| Hu Moments | 7D | Hu Moments, Solidity, Extent, Compactness, Aspect Ratio, Roundness | Log transform | L2 | Hình dạng bao quát của vật thể |
| HOG sử dụng PCA | 64D | HOG 9×9 cells, 9 bins, PCA giảm xuống 64D | RobustScaler | L2 | Gradient cục bộ - phân biệt chi tiết cấu trúc |

## Đặc trưng về màu sắc

Cấu trúc không gian màu HSV:

* H (hue - sắc thái): Biểu diễn loại màu sắc thuần túy (đỏ, vàng, xanh...).
* S (saturation - độ bão hòa): Biểu diễn độ rực rỡ của màu. Giúp phân biệt các màu tươi với các màu nhạt hoặc xám.
* V (value - giá trị độ sáng): Biểu diễn cường độ sáng của điểm ảnh, từ tối đến sáng.

### Color moments

![](data:image/jpeg;base64...)

Hình : Quy trình trích rút Color moments

Color moments là phương pháp mô tả phân bố màu sắc của ảnh dựa trên các đặc trưng thống kê. Trong không gian màu HSV, thay vì tính toán trên toàn bộ ảnh một cách đồng nhất thì ta thống kê tuyến tính cho kênh saturation, value và thống kê vòng cho kênh hue.

Ba moment được sử dụng:

***Moment bậc 1: giá trị trung bình (mean)***

trong đó:

: kênh màu đang xét,

: pixel j của ảnh,

tổng số điểm ảnh

giá trị cường độ của pixel tại kênh màu

: giá trị trung bình của kênh .

***Ý nghĩa***: cao cho biết ảnh sáng, cho thấy ảnh tối. cao cho biết màu sắc rực rỡ còn thấp cho thấy ảnh xỉn, nhạt màu hoặc xám.

***Moment bậc 2: độ lệch chuẩn (standard deviation)***

trong đó:

: kênh màu đang xét,

: độ lệch chuẩn của kênh .

***Ý nghĩa***: Đo lường sự phân tán màu sắc. thấp nghĩa là độ bão hòa của các pixel gần như nhau, đối tượng hoặc có màu rất rực rỡ hoặc rất xỉn; thể hiện ảnh có nhiều chi tiết hoặc nhiều vùng khác biệt về độ tươi. thấp tức độ sáng đồng đều, ít tương phản sáng tối. cao tức có biến động độ sáng mạnh.

***Moment bậc 3: độ lệch (skewness)***

trong đó:

: kênh màu đang xét,

: độ lệch của kênh .

***Ý nghĩa***: Mô tả tính bất đối xứng của phân phối. Nó giúp phân biệt các vùng ảnh có cùng độ sáng trung bình nhưng phân bố điểm sáng/tối khác nhau.

***Xử lý đặc biệt cho kênh hue***

Circular mean (trung bình vòng): Chuyển đổi giá trị góc sang tọa độ trên đường tròn đơn vị, tính trung bình các tọa độ đó rồi chuyển ngược lại về dạng góc.

Circular standard deviation (độ lệch chuẩn vòng): đại diện cho độ dài của vector tổng. Nếu gần bằng 1, các màu sắc tập trung tại một hướng (ít đa dạng). Nếu gần bằng 0, màu sắc phân bố tản mác khắp vòng tròn màu.

**Lý do chọn:**

* Tính tinh gọn (Compactness): Tổng cộng chỉ có 9 chiều (3 moments × 3 kênh) tạo thành một vector đặc trưng. Điều này giúp tốc độ so truy vấn trong CSDL nhanh hơn.
* Tính bất biến (Invariance): Đặc trưng này không thay đổi khi con vật trong video di chuyển (tịnh tiến), quay hoặc thay đổi kích thước trong khung hình (scaling). Skewness phân biệt phân bố màu đối xứng vs. lệch (hữu ích cho lông vằn/đốm).
* Tính phân loại (Discriminative): Đặc biệt mạnh mẽ trong việc phân biệt các loài dựa trên màu sắc đặc trưng:

**Kết quả trung gian**

**![](data:image/png;base64...)**

Hình : R-frame đại diện của video jay12.mp4

![](data:image/png;base64...)

Hình : Color moments của r\_frame\_bluejay\_jay12\_f00.png

![](data:image/png;base64...)

Hình : R-frame của panda12.mp4

![](data:image/png;base64...)

Hình : Color moments của r\_frame\_panda\_panda12\_f01.png

![](data:image/png;base64...)

Hình : R-frame của tiger10.mp4

![](data:image/png;base64...)

Hình : Color moments của r\_frame\_tiger\_tiger10\_f00.png

**![](data:image/png;base64...)**

Hình : Áp dụng kỹ thuật giảm chiều t-SNE để trực quan hóa Color moments

**Giá trị thông tin:** Màu chủ đạo & phân bố sáng của đối tượng. Chẳng hạn với ba loài blue jay, panda và tiger có màu sắc đặc biệt:

* Panda: thấp (trắng đen không bão hòa màu), có sự phân cực rõ rệt.
* Tiger: tập trung ở vùng cam/vàng, phản ánh các sọc đen tương phản.
* Bluejay: nằm ở dải màu lam, độ bão hòa thường cao.

### HSV histogram

![](data:image/jpeg;base64...)

Hình : Quy trình trích rút HSV histogram

Bảng : Cấu hình HSV histogram

|  |  |  |  |
| --- | --- | --- | --- |
| **Kênh** | **Số bin** | **Miền giá trị** | **Lý do** |
| Hue | 12 | [0, 180] | Chia vòng tròn màu thành 12 vùng sắc thái chính giúp phân biệt rõ các loài có màu sắc tương đồng (ví dụ: xanh lá của nền vs. xanh lam của chim Bluejay). |
| Saturation | 4 | [0, 256] | Số bin thấp vì độ bão hòa chỉ đóng vai trò bổ trợ cho sắc thái trong việc nhận dạng loài. |
| Value | 4 | [0, 256] | Số bin thấp để tăng tính bất biến với sự thay đổi của ánh sáng môi trường trong video. |
| Tổng cộng | 192 |  |  |

Sau đó, để giúp cho HSV histogram không bị phụ thuộc vào số lượng pixel của ảnh, ta áp dụng chuẩn hóa L1-normalization:

trong đó:

: chỉ số của bin trong histogram

: tổng số bin (192).

*:* số lượng pixel trong bin thứ .

: giá trị xác suất của bin sau chuẩn hóa.

Sau khi chuẩn hóa, tổng giá trị của vector bằng 1. Vector này trở thành một hàm mật độ xác suất đại diện cho màu sắc, cho phép so sánh độ tương đồng giữa các ảnh có độ phân giải khác nhau.

Histogram chỉ được tính trên vùng object (sử dụng mask từ bước tách nền), không tính trên nền đen. Điều này đảm bảo đặc trưng phản ánh màu sắc của con vật, không phải nền ảnh.

**Độ đo khoảng cách trên HSV histogram: Chi-squared**

trong đó:

: giá trị bin thứ sau chuẩn hóa L1 của histogram của ảnh truy vấn; giá trị bin thứ sau chuẩn hóa L1 của r-frames sau khi được chuẩn hóa trong database.

: hằng số rất nhỏ để tránh lỗi chia cho 0.

Khoảng cách chi-square giúp phạt mạnh sự khác biệt ở bins có tần suất cao (màu chủ đạo), ít phạt ở bins thưa.

**![](data:image/png;base64...)**

Hình : R-frame của jay12.mp4

![](data:image/png;base64...)

Hình : HSV histogram của ảnh trên

Trực quan hóa các giá trị của HSV histogram:

![](data:image/png;base64...)

Hình : Áp dụng t-SNE để trực quan hóa HSV histogram

**Lý do chọn:**

* Phân biệt màu sắc hiệu quả
* Bất biến với biến đổi hình học: histogram không phụ thuộc vào vị trí, xoay, kích thướch
* Kết hợp tốt với Color moments
* Ngoài ra: Việc chọn số bin 12×4×4 là dung hòa giữa độ phân giải và tránh overfitting trên tập 10 loài, đồng thời vẫn giữ được kích thước đặc trưng vừa phải (192 chiều).

**Giá trị thông tin:**

* Phân biệt được tốt: blue jay vs budgie vs tiger (nhờ dải Hue và S khác biệt).
* Phân biệt kém: các loài màu nâu/xám (bear, porcupine, elephant).

## Đặc trưng về texture

### Lý thuyết về Local Binary Pattern

Local Binary Pattern (LBP) là phương pháp mô tả texture cục bộ. Ý tưởng cốt lõi của LBP là so sánh giá trị pixel trung tâm với các pixel lân cận để tạo ra một mã nhị phân mô tả cấu trúc texture tại điểm đó.

Công thức tổng quát:

trong đó:

: giá trị cường độ tại pixel trung tâm

: giá trị cường độ tại pixel lân cận thứ

nếu , ngược lại

Thứ tự chạy từ 0 đến 7 tương ứng với các góc 0°, 45°, 90°,…, 315° theo chiều ngược chiều kim đồng hồ.

![](data:image/png;base64...)

Hình : Minh họa LBP

Ở ví dụ trên, giá trị thập phân của LBP là 110000112 = 19510.

Nhận thấy rằng, khi chuyển từ ma trận LBP (LBP map) sang biểu đồ tần suất (histogram), ta bị mất đi thông tin vị trí toàn cục. Đổi lại, LBP có tính bất biến (Invariance) với phép tịnh tiến và kích thước của foreground từ ảnh được tách nền.

### Sử dụng LBP được cải tiến: Uniform LBP

![](data:image/jpeg;base64...)

Hình : Quy trình trích rút đặc trưng Uniform LBP

Với LBP truyền thống, ta cần 256 bin để lưu 256 giá trị histogram cho LBP pattern. Vector LBP hiện bị nhiễu và dư thừa thông tin. Sử dụng khái niệm mẫu đồng nhất (Uniform Pattern) giúp giảm chiều LBP từ 256D xuống còn 56D.

Một mẫu nhị phân (8-bit) được coi là đồng nhất nếu số lần thay đổi từ bit 0 sang bit 1 (hoặc ngược lại) khi duyệt vòng tròn chuỗi bit đó nhỏ hơn hoặc bằng 2. Ký hiệu . Ojala đã chứng minh rằng: Trong các ảnh tự nhiên, hơn 90% các mẫu pixel rơi vào nhóm Uniform ().

* Ví dụ đồng nhất ): 00011100 (có 2 lần chuyển từ 0 → 1 và từ 1 → 0).
* Ví dụ không đồng nhất (): 01010100 (có 6 lần chuyển).

Có 58 mẫu LBP thỏa mãn, giá trị . Ta ký hiệu số lượng bit 1 là k. Nhận thấy rằng, trong các mâu LBP có hai giá trị cực đoan đại diện cho các vùng không có sự biến đổi rõ rệt về cường độ sáng:

* k = 0 (Mẫu 00000000): Pixel trung tâm sáng hơn hoặc bằng tất cả các pixel lân cận.
* k = 8 (Mẫu 11111111): Pixel trung tâm tối hơn tất cả các pixel lân cận.

Các vùng lông có màu sắc đồng nhất (ứng với k = 0, 8) thường không mang lại nhiều thông tin đặc trưng để phân biệt giữa các loài bằng các vùng cạnh (edges) hay đốm (spots). Do đó, ta loại bỏ hai mâu này. → Uniform LBP 56D.

**Lý do lựa chọn:**

* Giảm chiều dữ liệu, tránh overfitting
* Bắt kết cấu đặc trưng của lông da động vật
* Bền vững với thay đổi độ sáng và xoay
* Tập trung vào thông tin kết cấu thuần túy, giảm nhiễu

**Giá trị thông tin của LBP**

* Tiger, leopard có đặc điểm là họa tiết sọc, đốm to, rõ nét. ULBP mang lại thông tin rất cao - pattern dạng cạnh và góc nổi bật, histogram có peak ở các bin đại diện cho đường biên.
* Porcupine có gai nhọn, kết cấu gai. ULBP mang lại giá trị thông tin cao: nhiều pattern dạng điểm, chấm.

![](data:image/png;base64...)

Hình : Trực quan hóa đặc trưng LBP

![](data:image/png;base64...)

Hình : ULBP tổng hợp của leopard, porcupine, tiger, panda

## Đặc trưng về hình dạng

### Hu Moments

![](data:image/jpeg;base64...)

Hình : Quy trình trích rút Hu moments

***Giai đoạn 1: Tính moment cơ bản (Raw Moments)***

Đầu tiên, hệ thống tính toán các moment không gian bậc dựa trên mặt nạ nhị phân (kênh Alpha):

Ta thấy, với , trở thành: , tức tổng diện tích vật thể (tổng số lượng pixel trắng).

: Dùng để xác định tọa độ trọng tâm của con vật:

***Giai đoạn 2: Moment trung tâm (Central Moments) bất biến tịnh tiến***

Để đặc trưng không thay đổi dù con vật đứng ở bất kỳ đâu trong khung hình, ta dời gốc tọa độ về trọng tâm :

**Ý nghĩa**: Phép trừ giúp triệt tiêu vị trí tuyệt đối. Bây giờ, hình dáng của con Voi ở góc trái hay góc phải ảnh đều cho ra cùng một bộ

***Giai đoạn 3: Moment trung tâm chuẩn hóa (Normalized Central Moments) - Bất biến tỷ lệ***

Để đặc trưng không đổi khi con vật to hay nhỏ, ta chia cho diện tích đã được lũy thừa:

**Ý nghĩa**: Triệt tiêu yếu tố kích thước. Một con Hươu cao cổ đứng xa (nhỏ) và đứng gần (to) sẽ có cùng giá trị .

**Giai đoạn 4: 7 chỉ số Hu moments, bất biến phép xoay**

* h1: Phân bố khối lượng tổng thể
* h2: Sự bất đối xứng theo trục
* h3: Đặc điểm góc cạnh
* h4: Phân tán theo đường chéo
* h5: Bất biến với phản chiếu
* h6: Phân bố không đối xứng
* h7: Phân biệt gương ảnh

***Giai đoạn 5: Chuẩn hóa Log scale (Log transformation)***

Do các giá trị Hu Moments thường rất nhỏ, phép log đưa các giá trị về một dải số thực dễ quản lý (ví dụ từ 1.0 đến 20.0), giúp việc tính khoảng cách giữa ảnh query và database trở nên ổn định hơn.

**Lý do lựa chọn**

* Bất biến với tịnh tiến, xoay, tỷ lệ (scale invariant): quan trọng vì ảnh động vật có kích thước và góc chụp khác nhau.
* Mô tả hình dạng tổng thể (silhouette) mà không phụ thuộc vào màu sắc hay kết cấu.
* Sô chiều thấp (7 chiều) dễ kết hợp với các đặc trưng khác, tránh overfitting.
* Bổ sung thông tin độc lập với màu và texture, giúp phân biệt các loài có hình dáng đặc trưng.

**Giá trị thông tin**

* Phân biệt rất tốt: voi (thân to, chân cột), hươu cao cổ (cao, cổ dài), kangaroo (đứng hai chân, đuôi), blue jay do dáng chim khác thú bốn chân.
* Phân biệt khá: gấu (tròn, mập), báo (dáng mèo lớn, có thể gần nhau nhưng hơi khác tỉ lệ), nhím (hình bầu dục, gai có thể làm thay đổi biên dạng).
* Khó phân biệt giữa hổ và báo nếu cùng tư thế, cần thêm texture.
* Nhìn chung, Hu moments bổ sung thông tin hữu ích, đặc biệt phân tách nhóm chim và thú, và các loài có dáng khác biệt.

**Kết quả trung gian**

Bảng : Giá trị Hu moments đã qua Log transform của các con vật có đặc trưng mạnh về shape

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | H1 | H2 | H3 | H4 | H5 | H6 | H7 |
| **jay13**  **![](data:image/png;base64...)** | 3.045 | 6.579 | 9.457 | 9.961 | 19.685 | 13.369 | 20.274 |
| **elephant60**  **![](data:image/png;base64...)** | 3.076 | 7.365 | 11.003 | 10.968 | -21.954 | -14.992 | 23.562 |
| **giraffe50**  **![](data:image/png;base64...)** | 2.819 | 5.945 | 8.948 | 9.554 | 18.994 | 12.649 | -18.924 |
| **kangaroo9**  **![](data:image/png;base64...)** | 2.927 | 6.255 | 8.972 | 9.220 | 18.317 | 12.382 | -19.428 |
| **leo56**  **![](data:image/png;base64...)** | 2.982 | 6.676 | 10.366 | 11.39 | 22.446 | -14.965 | 22.400 |

### HOG Features

![](data:image/jpeg;base64...)

Hình : Quy trình trích rút HOG

HOG là đặc trưng mô tả phân bố hướng của gradient cục bộ trong ảnh. Gradient phản ánh cạnh (edge) và biên (boundary), là các thông tin cấu trúc quan trọng để nhận dạng đối tượng.

***Bước 1: Tính gradient***

Với mỗi pixel trong ảnh xám (được chuyển từ ảnh chứa object được chuẩn hóa từ r-frames ở hệ RGB sang ảnh xám), ta tính gradient theo trục : và theo trục : bằng bộ lọc Sobel đơn giản:

Từ đó, tính độ lớn (magnitude) và hướng (orientation) của gradient:

* Độ lớn:
* Hướng:

Trong HOG, hướng thường được giới hạn trong khoảng .

***Chia cell và tính histogram***

Ảnh chứa object đầu vào có kích thước 512×512 pixels được resize về kích thước 64×64. Ảnh 64×64 được chia thành các cell có kích thước 8×8 pixel.

Số lượng cell là: .

Với mỗi cell, ta tạo một histogram gồm 9 bins (tương ứng số hướng: orientations=9), mỗi bin đại diện cho một khoảng góc .

Mỗi pixel trong cell sẽ đóng góp giá trị độ lớn vào bin tương ứng với góc .

***Chuẩn hóa dùng block (block normalization)***

Khi độ sáng của ảnh tăng thì cho độ lớn gradient thay đổi rất mạnh. Nếu chỉ dung histogram của từng cell riêng lẻ, các giá trị này rất nhạy cảm với ánh sáng. Trong thuật toán HOG, block là một vùng không gian lớn hơn được tạo thành bằng cách nhóm một hoặc nhiều các cell lại với nhau. Block tính tổng năng lượng của tất cả các histogram, giúp ổn định HOG.

1. L2-norm: Giả sử là vector histogram của block:
2. Clipping: Giới hạn các giá trị trong vector không vượt quá 0.2.
3. Renormalize**:** Chuẩn hóa lại một lần nữa bằng L2-norm để đảm bảo tổng bình phương bằng 1.

***Tổng hợp vector đặc trưng***

Ta áp dụng block chứa 1×1 cell, khi đó:

Số lượng block ngang: 8

Số lượng block dọc: 8

Tổng số block: 8 × 8 = 64.

Số đặc trưng của một block ~ số lượng bins histogram của một cell: 9.

Tổng số chiều: 64 (blocks) × 9 = 576 chiều.

**Giảm chiều sử dụng kỹ thuật PCA**

Dữ liệu trong không gian nhiều chiều (576D) thường có hiện tượng "dư thừa". Nhiều đặc trưng (chiều) có thể biến thiên cùng nhau hoặc có những chiều chứa rất ít sự thay đổi (nhiễu). PCA tìm ra những hướng mới mà tại đó dữ liệu biến thiên mạnh nhất. Áp dụng PCA với HOG để nén số chiều từ 576 xuống 64 chiều.

**Lý do lựa chọn**

* Mô tả cấu trúc hình dạng và bố cục cơ thể: HOG trích xuất phân bố hướng gradient cục bộ, rất nhạy với đường biên (silhouette) và các cạnh bên trong (đầu, chân, đuôi, cổ).

Với ảnh đã tách nền, HOG tập trung vào hình dạng tổng thể và tư thế, bổ sung thông tin mà Hu Moments (chỉ 7 chiều) không thể hiện chi tiết không gian.

* Bất biến một phần với thay đổi ánh sáng và độ tương phản
* Kết hợp mạnh với các đặc trưng khác: HOG tập trung vào cạnh và hình dáng cục bộ, trong khi ULBP tập trung vào kết cấu bề mặt (lông, da, vân), còn color moments và HSV histogram tập trung vào màu sắc.

**Giá trị thông tin**

* Giraffe: Cổ dài, chân cao, thân dốc: gradient tập trung theo hướng dọc dọc theo cổ và chân, tạo signature riêng.
* Elephant: Thân tròn, tai to, vòi dài, chân cột: đường biên cong lớn, vòi tạo gradient cong đặc biệt
* Kangaroo: Đứng hai chân, đuôi dài, chân sau to: hình dạng tam giác với gradient mạnh ở chân và đuôi
* Bluejay & Budgie: dáng chim: đầu nhỏ, cánh, đuôi: khác biệt hoàn toàn với thú bốn chân do gradient phân bố theo chiều ngang của cánh và đuôi

**Kết quả trung gian**

![](data:image/png;base64...)

Hình : HOG feature của giraffe50

![](data:image/png;base64...)

Hình : HOG của elephant60

![](data:image/png;base64...)

Hình : HOG của kangaroo9

![](data:image/png;base64...)

Hình : HOG của jay13

![](data:image/png;base64...)

Hình : HOG của leo56

## Chuẩn hóa các giá trị đặc trưng

***L1-normalization***

HSV histogram và ULBP được chuẩn hóa bằng L1-normalization.

trong đó:

: chỉ số của bin trong histogram

: tổng số bin

Sau khi chuẩn hóa, tổng giá trị của vector bằng 1. Mỗi bin trong histogram sau khi chia cho tổng L1 sẽ đại diện cho tỉ lệ phần trăm.

***Robust Scaler***

Color moments và HOG chuẩn hóa bằng Robust Scaler trước khi được sử dụng để tính khoảng cách.

Các phương pháp như min-max scaling hay standard scaling (sử dụng z-score) rất nhạy cảm với giá trị ngoại lai. Robust scaler giải quyết vấn đề này bằng cách sử dụng trung vị và khoảng tứ phân vị để chuẩn hóa:

trong đó

là tứ phân vị thứ nhất

là trung vị

là tứ phân vị thứ ba

là khoảng chứa 50% dữ liệu tập trung ở giữa.

Robust scaler đầu tiên loại bỏ độ lệch tâm bằng phép trừ cho median, điều này giúp dịch chuyển phân phối sao cho điểm trung tâm của dữ liệu nằm tại 0. Phép chia cho IQR giúp co giãn dữ liệu dựa trên vùng tập trung đông đúc nhất (khoảng giữa 25% đến 75%). Vì các outliers nằm ngoài khoảng này, chúng không tham gia vào việc quyết định "thang đo" (scale) của các đặc trưng thông thường.

***Log transform***

Hu Moments có giá trị rất nhỏ, phép log đưa các giá trị về một dải số thực dễ quản lý:

# Xây dựng cơ sở dữ liệu và hệ thống tìm kiếm

## Lưu trữ CSDL đặc trưng

### Kho đặc trưng dạng tệp nén (video\_feature\_store.npz)

Toàn bộ đặc trưng của 548 r-frame trích xuất từ 510 video được lưu vào một tệp nén định dạng NPZ (NumPy Compressed Archive) với kích thước 809 KB. Đây là định dạng lưu trữ mảng đa chiều của NumPy, hỗ trợ nén dữ liệu số thực dấu phẩy động một cách hiệu quả. Mỗi r-frame tương ứng với một hàng dữ liệu trong các mảng, cho phép truy xuất theo chỉ số nguyên với tốc độ O(1).

Tệp NPZ lưu trữ đồng thời hai nhóm dữ liệu chính. Nhóm thứ nhất là các vector đặc trưng đã được chuẩn hóa, gồm:

1. combined\_features (548×328, float32) là vector tổng hợp 328 chiều sẵn sàng để tính độ tương đồng:

* color\_moments (548×9) là Color Moments đã qua RobustScaler
* color\_hist (548×192) là HSV Histogram đã chuẩn hóa L1
* texture (548×56) là Uniform LBP
* shape (548×7) là Hu Moments log-scale
* hog\_pca (548×64) là HOG sau khi giảm chiều PCA

1. Nhóm thứ hai là metadata tra cứu, bao gồm:

* video\_ids (tên định danh dạng {category}\_{stem})
* frame\_names (tên tệp r-frame dạng r\_frame\_{category}\_{stem}\_f{idx}.png)
* categories (nhãn loài)
* filenames (tên video gốc)
* paths (đường dẫn tuyệt đối)
* Các thông số kỹ thuật frame\_count, fps, duration\_sec, width, height, size\_bytes.

Việc tách biệt dữ liệu đặc trưng và siêu dữ liệu trong cùng một tệp mang lại hai lợi ích: (1) toàn bộ ma trận combined\_features có thể được nạp vào RAM một lần duy nhất khi khởi động ứng dụng, tránh I/O lặp đi lặp lại trong quá trình truy vấn; (2) chỉ số hàng được dùng làm khóa liên kết duy nhất, không cần JOIN hay truy vấn phụ khi ánh xạ kết quả similarity về thông tin video.

![](data:image/png;base64...)

Hình : Thông tin được lưu

### Cơ sở dữ liệu vector ChromaDB

ChromaDB là một cơ sở dữ liệu vector mã nguồn mở, được thiết kế chuyên biệt để lưu trữ và tìm kiếm embedding. Hệ thống sử dụng ChromaDB ở chế độ PersistentClient, lưu dữ liệu trực tiếp xuống đĩa tại thư mục artifacts/chroma/, đảm bảo dữ liệu tồn tại xuyên suốt các lần khởi động ứng dụng mà không cần build lại index.

Hệ thống định nghĩa một collection duy nhất có tên video\_similarity. Mỗi bản ghi trong collection tương ứng với một r-frame và bao gồm ba thành phần:

* id là tên r-frame (ví dụ: r\_frame\_bear\_be1\_f00.png) đóng vai trò khóa chính duy nhất;
* embedding là vector combined\_features 328 chiều (float32) đã được chuẩn hóa đầy đủ;
* metadata là một đối tượng JSON lưu các trường tra cứu gồm video\_id, category, filename, path, frame\_index, frame\_count, fps, duration\_sec, width, height, size\_bytes, frame\_strategy, và vector\_mode.

Sau khi indexing hoàn tất, collection video\_similarity chứa 548 bản ghi với chiều embedding là 328. Dữ liệu được lưu vật lý trong tệp chroma.sqlite3 (kích thước 2.256 MB) và các tệp chỉ mục HNSW nhị phân (data\_level0.bin, header.bin, length.bin, link\_lists.bin) để hỗ trợ tìm kiếm gần đúng nhanh (Approximate Nearest Neighbor). Ngoài ra, tệp index\_manifest.json ghi lại toàn bộ thông số của lần indexing gần nhất (tên collection, đường dẫn các artifact, số lượng bản ghi, chiều vector, chiến lược trích r-frame, chế độ vector) nhằm phục vụ kiểm tra tính nhất quán khi khởi động ứng dụng.

### Các model artifact

Để đảm bảo ảnh truy vấn được chuẩn hóa bằng đúng các tham số đã dùng khi xây dựng CSDL, hệ thống lưu hai tệp model artifact tại thư mục artifacts/models/.

Tệp feature\_scalers.joblib (150 KB) lưu một đối tượng FeatureModels chứa bốn RobustScaler được fit trên toàn bộ 548 r-frame trong bộ dữ liệu: color\_moment\_scaler (fit trên ma trận 548×9 Color Moments), texture\_scaler (fit trên 548×56 Uniform LBP), shape\_scaler (fit trên 548×7 Hu Moments), và hog\_pca\_scaler (fit trên 548×64 HOG-PCA). Tệp hog\_pca.joblib (148 KB) lưu riêng đối tượng PCA với n\_components=64, được fit trên ma trận HOG thô 548×576. Mô hình PCA này giải thích 65,7% tổng phương sai của dữ liệu HOG gốc, cho thấy 64 thành phần chính đủ để nắm bắt các đặc trưng gradient quan trọng nhất của tập dữ liệu động vật.

Cả hai tệp được serialize bằng joblib, đảm bảo tốc độ load nhanh hơn pickle tiêu chuẩn đối với các đối tượng NumPy lớn. Khi ứng dụng Streamlit khởi động, hai tệp này được nạp một lần duy nhất vào bộ nhớ thông qua decorator @st.cache\_resource, và tái sử dụng cho toàn bộ các lần truy vấn trong phiên làm việc.

### Quy trình xây dựng index (build\_chroma\_index.py)

Toàn bộ quy trình xây dựng CSDL được tự động hóa trong script scripts/build\_chroma\_index.py, chạy theo chế độ multi (INDEX\_VECTOR\_MODE="multi"), nghĩa là mỗi video có thể sinh ra nhiều r-frame (tối đa 5) thay vì chỉ một. Quy trình gồm năm bước tuần tự:

* Nạp metadata: đọc tệp artifacts/metadata/videos.csv chứa thông số kỹ thuật của 510 video (video\_id, category, filename, path, frame\_count, fps, duration\_sec, width, height, size\_bytes).
* Trích rút đặc trưng thô: với mỗi video, gọi extract\_video\_feature\_bundles() để thu tối đa 5 r-frame bằng thuật toán Avg-Histogram Anchor, sau đó chạy toàn bộ pipeline tách nền và trích đặc trưng (Color Moments, HSV Histogram, Uniform LBP, Hu Moments, HOG thô 576D) cho từng r-frame.
* Fit models: sau khi thu đủ 548 r-frame, gọi fit\_models\_from\_raw\_features() để fit PCA (576→64D) trên toàn bộ HOG thô, và fit bốn RobustScaler trên Color Moments, Uniform LBP, Hu Moments, và HOG-PCA tương ứng. Đây là bước fit duy nhất, đảm bảo các scaler phản ánh đúng phân phối của toàn bộ tập dữ liệu.
* Transform và lưu kho đặc trưng: transform từng r-frame bằng các model vừa fit để tạo vector combined\_features 328 chiều, sau đó ghi toàn bộ vào tệp video\_feature\_store.npz và lưu hai model artifact ra đĩa.
* Nạp vào ChromaDB: xóa collection cũ (nếu có), tạo lại collection video\_similarity, và upsert toàn bộ 548 bản ghi (id, embedding, metadata) trong một lần gọi collection.add(). Cuối cùng, ghi tệp index\_manifest.json để ghi nhận trạng thái index.

## Cơ chế tìm kiếm và đo độ tương đồng

Khi người dùng upload một ảnh truy vấn, hệ thống chạy toàn bộ pipeline trích đặc trưng giống hệt quy trình indexing:

* Tách nền bằng rembg.
* Chuẩn hóa về 512×512.
* Trích 5 nhóm đặc trưng.
* Transform bằng đúng các scaler.

Kết quả là một vector combined\_features 328 chiều đại diện cho ảnh truy vấn.

![](data:image/jpeg;base64...)

Hình : Quá trình truy vấn ảnh

Hệ thống sử dụng Hybrid Similarity Metric kết hợp hai loại độ đo khác nhau tùy theo bản chất của từng nhóm đặc trưng. Với HSV Histogram (192D), vì đây là phân phối xác suất đã chuẩn hóa L1, hệ thống dùng Chi-Squared Distance là độ đo phù hợp nhất để so sánh histogram vì nó nhạy với sự khác biệt ở các bin có giá trị thấp:

Với bốn nhóm còn lại (Color Moments 9D, Uniform LBP 56D, Hu Moments 7D, HOG-PCA 64D), hệ thống dùng L2 Distance. Các khoảng cách được chuyển về dạng similarity bằng hàm nghịch đảo để đưa về cùng thang điểm [0, 1]:

Điểm similarity tổng hợp cuối cùng là tổ hợp tuyến tính có trọng số:

với trọng số:

## Multi-Frame Video Ranking

Vì mỗi video có thể có nhiều r-frame đại diện (tối đa 5, trung bình 1,07 r-frame/video trong bộ dữ liệu hiện tại), hệ thống cần một chiến lược tổng hợp điểm từ nhiều r-frame về một điểm duy nhất cho mỗi video trước khi xếp hạng.

Hệ thống áp dụng chiến lược MAX Aggregation: điểm đại diện của một video bằng điểm similarity cao nhất trong tất cả các r-frame thuộc video đó

Lý do chọn MAX thay vì MEAN hay MIN: trong bài toán truy vấn ảnh-sang-video, nếu bất kỳ r-frame nào của video khớp tốt với ảnh truy vấn, video đó xứng đáng được xét là kết quả liên quan. MAX đảm bảo một r-frame đại diện chất lượng cao không bị kéo xuống bởi các r- frame chụp ở góc hay điều kiện ánh sáng kém hơn trong cùng video.

Quy trình thực hiện cụ thể: sau khi tính S(q, i) cho toàn bộ 548 r-frame, hệ thống nhóm kết quả theo video\_id (parse từ tên r-frame dạng r\_frame\_{category}\_{stem} \_f{idx}.png ), lấy giá trị MAX trong mỗi nhóm, rồi sắp xếp 510 video theo thứ tự giảm dần. Top-5 video có điểm cao nhất được trả về làm kết quả truy vấnDemo & đánh giá kết quả đạt được

# Demo

## Demo

### Giao diện ứng dụng

Ứng dụng demo được xây dựng bằng Streamlit, chạy hoàn toàn trên máy cục bộ (localhost). Giao diện chia thành ba khu vực chức năng chính.

Khu vực đầu tiên là thanh thống kê hệ thống (dashboard header), hiển thị bốn chỉ số: tổng số video trong metadata (510 video), số loài động vật (10 loài), số r-frame trong kho đặc trưng (548 r-frame) và số bản ghi trong ChromaDB (548 bản ghi). Bên dưới là ba dòng trạng thái xác nhận tên collection, trạng thái index manifest và thư mục models đã sẵn sàng.

Khu vực thứ hai là bảng xem trước metadata (Dataset preview), hiển thị 20 dòng đầu của tệp videos.csv với các cột video\_id, category, filename, frame\_count, fps, duration\_sec, width, height, size\_bytes.

Khu vực thứ ba là khu vực truy vấn. Người dùng upload một ảnh JPEG/PNG, ảnh được hiển thị bên trái, hệ thống tự động chạy toàn bộ pipeline trích đặc trưng và trả về top-5 video kết quả xếp thành 5 cột ngang. Mỗi cột hiển thị tên video\_id, nhãn loài, tên tệp, điểm similarity và video player nhúng trực tiếp để phát video ngay trong giao diện.

![](data:image/png;base64...)

![](data:image/png;base64...)

### Kết quả truy vấn

Dưới đây là một số ví dụ minh họa kết quả truy vấn tiêu biểu, bao gồm cả trường hợp hệ thống nhận diện đúng và trường hợp nhận diện chưa chính xác để phân tích nguyên nhân.

**Trường hợp 1: Panda**

![](data:image/png;base64...)

**Trường hợp 2: Porcupine**

![](data:image/png;base64...)

**Trường hợp 3: Blue jay**

![](data:image/png;base64...)

## Đánh giá kết quả đạt được

### Những điểm đạt được

* Pipeline hoàn chỉnh end-to-end: Hệ thống thực thi toàn bộ chuỗi xử lý từ ảnh đầu vào đến top-5 video kết quả mà không cần bất kỳ can thiệp thủ công nào, bao gồm tách nền, chuẩn hóa, trích đặc trưng và tính similarity.
* Nhận diện tốt với loài có đặc trưng màu sắc đặc thù cao: Panda, Blue jay.
* Kiến trúc CSDL đúng thiết kế: Hệ thống hai lớp NPZ + ChromaDB hoạt động ổn định, tốc độ truy vấn trên 548 r-frame dưới 1 giây trên máy cục bộ không có GPU, đáp ứng yêu cầu demo thời gian thực.

### Hướng cải thiện đề xuất

* Hiệu chỉnh lại trọng số similarity: Giảm trọng số HSV Histogram từ 0,45 xuống khoảng 0,30, tăng trọng số HOG-PCA lên 0,20 để các đặc trưng cấu trúc đóng góp nhiều hơn khi màu sắc không đủ phân biệt.
* Cân bằng số r-frame theo loài: Áp dụng giới hạn tối đa r-frame trên mỗi loài (ví dụ 40 r-frame/loài) để tránh các loài có nhiều video áp đảo kết quả xếp hạng.
* Tăng cường bước tách nền: Với ảnh query, thử nhiều chiến lược tiền xử lý (white balance correction, contrast stretching) trước khi đưa vào rembg để giảm tỉ lệ mask lỗi trên ảnh ngoài trời.gfcrdesrwrw