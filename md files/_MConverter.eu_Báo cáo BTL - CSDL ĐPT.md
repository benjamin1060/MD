![](media/image1.png){width="6.625in" height="9.659522090988627in"}**HỌC VIỆN CÔNG NGHỆ BƯU CHÍNH VIỄN THÔNG**

**KHOA CÔNG NGHỆ THÔNG TIN**

![](media/image2.png){width="1.6145833333333333in" height="1.6145833333333333in"}

**BÁO CÁO BÀI TẬP LỚN**

**MÔN: HỆ CƠ SỞ DỮ LIỆU ĐA PHƯƠNG TIỆN**

**NHÓM 13 - ĐỀ TÀI: XÂY DỰNG HỆ CSDL LƯU TRỮ VÀ TÌM KIẾM ẢNH ĐỘNG VẬT BỐN CHÂN**

**Giảng viên: TS. Nguyễn Đình Hoá**

**Nhóm học phần: 04**

<table>
<colgroup>
<col style="width: 49%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th colspan="2"><blockquote>
<p><strong>Các thành viên trong nhóm</strong></p>
</blockquote></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><strong>Tên Thành viên</strong></td>
<td><strong>Mã số sinh viên</strong></td>
</tr>
<tr class="even">
<td>Ma Quyết Thành</td>
<td>B22DCCN792</td>
</tr>
<tr class="odd">
<td>Lâm Quốc Tú</td>
<td>B22DCCN713</td>
</tr>
<tr class="even">
<td>Nguyễn Tuyết Mai</td>
<td>B22DCCN</td>
</tr>
</tbody>
</table>

**Hà Nội -- 2026**

# LỜI CẢM ƠN

Lời đầu tiên, nhóm chúng em xin được gửi lời cảm ơn chân thành tới các thầy cô giáo của Học viện đã tận tình giảng dạy, truyền đạt những kiến thức và kinh nghiệm quý báu trong suốt quá trình học tập. Những kiến thức đó là nền tảng quan trọng giúp chúng em thực hiện bài tập lớn này.

Nhóm chúng em xin gửi lời cảm ơn sâu sắc đến Tiến sĩ Nguyễn Đình Hóa - giảng viên môn Hệ Cơ sở dữ liệu Đa phương tiện, đã tận tình hướng dẫn, chỉ bảo và hỗ trợ chúng em trong suốt quá trình thực hiện bài tập lớn. Những góp ý và định hướng của thầy là cơ sở quan trọng giúp nhóm hoàn thành bài tập này.

Với những kiến thức được học cùng với sự hướng dẫn của thầy, nhóm chúng em đã cố gắng hoàn thành bài tập lớn này. Tuy nhiên, do không thể tránh khỏi những hạn chế về thời gian và kinh nghiệm, báo cáo khó tránh khỏi những thiếu sót. Nhóm rất mong nhận được sự góp ý từ thầy để có thể hoàn thiện hơn.

# MỤC LỤC

[LỜI CẢM ƠN [2](#_Toc796676787)](#_Toc796676787)

[MỤC LỤC [3](#mục-lục)](#mục-lục)

[DANH MỤC HÌNH ẢNH [4](#danh-mục-hình-ảnh)](#danh-mục-hình-ảnh)

[DANH MỤC BẢNG BIỂU [4](#danh-mục-bảng-biểu)](#danh-mục-bảng-biểu)

[CHƯƠNG 1: GIỚI THIỆU BÀI TOÁN [5](#chương-1-giới-thiệu-bài-toán)](#chương-1-giới-thiệu-bài-toán)

[1.1. Mục tiêu đề tài [6](#mục-tiêu-đề-tài)](#mục-tiêu-đề-tài)

[1.2. Phạm vi đề tài [6](#phạm-vi-đề-tài)](#phạm-vi-đề-tài)

[1.3. Hướng tiếp cận [7](#hướng-tiếp-cận)](#hướng-tiếp-cận)

[CHƯƠNG 2: XÂY DỰNG VÀ CHUẨN HÓA BỘ DỮ LIỆU [7](#chương-2-xây-dựng-và-chuẩn-hóa-bộ-dữ-liệu)](#chương-2-xây-dựng-và-chuẩn-hóa-bộ-dữ-liệu)

[2.1. Yêu cầu đối với bộ dữ liệu [8](#yêu-cầu-đối-với-bộ-dữ-liệu)](#yêu-cầu-đối-với-bộ-dữ-liệu)

[2.2. Thu thập dữ liệu ảnh [8](#thu-thập-dữ-liệu-ảnh)](#thu-thập-dữ-liệu-ảnh)

[2.3. Phân tích dữ liệu thu thập được [8](#phân-tích-dữ-liệu-thu-thập-được)](#phân-tích-dữ-liệu-thu-thập-được)

[2.4. Tiền xử lý ảnh [13](#tiền-xử-lý-ảnh)](#tiền-xử-lý-ảnh)

[2.4.1. Tổng quan về các công cụ sẽ sử dụng [13](#tổng-quan-về-các-công-cụ-sẽ-sử-dụng)](#tổng-quan-về-các-công-cụ-sẽ-sử-dụng)

[a) YOLO [13](#a-yolo)](#a-yolo)

[b) Thư viện OpenCV [14](#b-thư-viện-opencv)](#b-thư-viện-opencv)

[c) Thư viện remgb [14](#c-thư-viện-remgb)](#c-thư-viện-remgb)

[c) Google Colab [15](#c-google-colab)](#c-google-colab)

[2.4.2. Quy trình tiền xử lý hình ảnh đầu vào [15](#quy-trình-tiền-xử-lý-hình-ảnh-đầu-vào)](#quy-trình-tiền-xử-lý-hình-ảnh-đầu-vào)

[2.5. Tổ chức lưu trữ dữ liệu ảnh [17](#tổ-chức-lưu-trữ-dữ-liệu-ảnh)](#tổ-chức-lưu-trữ-dữ-liệu-ảnh)

[2.6. Tổng kết chương [18](#tổng-kết-chương)](#tổng-kết-chương)

[CHƯƠNG 3: XÂY DỰNG BỘ ĐẶC TRƯNG ẢNH [19](#chương-3-trích-xuất-đặc-trưng-hình-ảnh)](#chương-3-trích-xuất-đặc-trưng-hình-ảnh)

[3.1. Tổng quan về đặc trưng của bộ dữ liệu đã chuẩn bị [20](#tổng-quan-về-đặc-trưng-của-bộ-dữ-liệu-đã-chuẩn-bị)](#tổng-quan-về-đặc-trưng-của-bộ-dữ-liệu-đã-chuẩn-bị)

[3.2. Danh sách các đặc trưng và lựa chọn đặc trưng [20](#danh-sách-các-đặc-trưng-và-lựa-chọn-đặc-trưng)](#danh-sách-các-đặc-trưng-và-lựa-chọn-đặc-trưng)

[3.7. Tổng kết chương [20](#tổng-kết-chương-1)](#tổng-kết-chương-1)

[CHƯƠNG 4: XÂY DỰNG CƠ SỞ DỮ LIỆU ĐẶC TRƯNG [20](#chương-4-xây-dựng-cơ-sở-dữ-liệu-đặc-trưng)](#chương-4-xây-dựng-cơ-sở-dữ-liệu-đặc-trưng)

[4.1. Yêu cầu lưu trữ dữ liệu đặc trưng [21](#yêu-cầu-lưu-trữ-dữ-liệu-đặc-trưng)](#yêu-cầu-lưu-trữ-dữ-liệu-đặc-trưng)

[4.2. Cấu trúc lưu trữ đặc trưng ảnh trong cơ sở dữ liệu [21](#cấu-trúc-lưu-trữ-đặc-trưng-ảnh-trong-cơ-sở-dữ-liệu)](#cấu-trúc-lưu-trữ-đặc-trưng-ảnh-trong-cơ-sở-dữ-liệu)

[4.4. Cơ chế truy vấn dữ liệu [23](#cơ-chế-truy-vấn-dữ-liệu)](#cơ-chế-truy-vấn-dữ-liệu)

[4.4.1. Độ đo khoảng cách [23](#độ-đo-khoảng-cách)](#độ-đo-khoảng-cách)

[4.4.2. Cơ chế truy vấn có trọng số [23](#cơ-chế-truy-vấn-có-trọng-số)](#cơ-chế-truy-vấn-có-trọng-số)

[4.4.3. Cơ chế fallback [24](#cơ-chế-fallback)](#cơ-chế-fallback)

[4.5. Quy trình tìm kiếm ảnh tương đồng [25](#quy-trình-tìm-kiếm-ảnh-tương-đồng)](#quy-trình-tìm-kiếm-ảnh-tương-đồng)

[4.6. Tổng kết chương [26](#tổng-kết-chương-2)](#tổng-kết-chương-2)

[CHƯƠNG 5: XÂY DỰNG HỆ THỐNG TÌM KIẾM ẢNH [26](#chương-5-xây-dựng-hệ-thống-tìm-kiếm-ảnh)](#chương-5-xây-dựng-hệ-thống-tìm-kiếm-ảnh)

[5.1. Kiến trúc tổng thể hệ thống [27](#kiến-trúc-tổng-thể-hệ-thống)](#kiến-trúc-tổng-thể-hệ-thống)

[1. Giai đoạn Offline [27](#giai-đoạn-offline)](#giai-đoạn-offline)

[5.2. Sơ đồ khối hệ thống [28](#sơ-đồ-khối-hệ-thống)](#sơ-đồ-khối-hệ-thống)

[2. Preprocessing: Thực hiện các bước tiền xử lý để chuẩn hóa ảnh trước khi trích xuất đặc trưng, bao gồm: [28](#preprocessing-thực-hiện-các-bước-tiền-xử-lý-để-chuẩn-hóa-ảnh-trước-khi-trích-xuất-đặc-trưng-bao-gồm)](#preprocessing-thực-hiện-các-bước-tiền-xử-lý-để-chuẩn-hóa-ảnh-trước-khi-trích-xuất-đặc-trưng-bao-gồm)

[4. Similarity Matching: Tính toán mức độ tương đồng giữa vector truy vấn và các vector lưu trong cơ sở dữ liệu. [28](#similarity-matching-tính-toán-mức-độ-tương-đồng-giữa-vector-truy-vấn-và-các-vector-lưu-trong-cơ-sở-dữ-liệu.)](#similarity-matching-tính-toán-mức-độ-tương-đồng-giữa-vector-truy-vấn-và-các-vector-lưu-trong-cơ-sở-dữ-liệu.)

[5. Feature Database: Lưu trữ các vector đặc trưng đã được xây dựng từ giai đoạn offline. [29](#feature-database-lưu-trữ-các-vector-đặc-trưng-đã-được-xây-dựng-từ-giai-đoạn-offline.)](#feature-database-lưu-trữ-các-vector-đặc-trưng-đã-được-xây-dựng-từ-giai-đoạn-offline.)

[6. Output Ranked Images: Trả về danh sách các ảnh tương tự nhất theo thứ tự xếp hạng. [29](#output-ranked-images-trả-về-danh-sách-các-ảnh-tương-tự-nhất-theo-thứ-tự-xếp-hạng.)](#output-ranked-images-trả-về-danh-sách-các-ảnh-tương-tự-nhất-theo-thứ-tự-xếp-hạng.)

[5.3. Quy trình xử lý ảnh truy vấn [29](#quy-trình-xử-lý-ảnh-truy-vấn)](#quy-trình-xử-lý-ảnh-truy-vấn)

[5.4. Trích xuất đặc trưng ảnh đầu vào [30](#trích-xuất-đặc-trưng-ảnh-đầu-vào)](#trích-xuất-đặc-trưng-ảnh-đầu-vào)

[5.4.1 Đặc trưng màu sắc [30](#đặc-trưng-màu-sắc)](#đặc-trưng-màu-sắc)

[5.4.2 Đặc trưng hình dạng [30](#đặc-trưng-hình-dạng)](#đặc-trưng-hình-dạng)

[5.4.3 Đặc trưng kết cấu: LBP Histogram [31](#đặc-trưng-kết-cấu-lbp-histogram)](#đặc-trưng-kết-cấu-lbp-histogram)

[5.4.4 Đặc trưng biên dạng: HOG [31](#đặc-trưng-biên-dạng-hog)](#đặc-trưng-biên-dạng-hog)

[5.4.5 Vector đặc trưng tổng hợp [31](#vector-đặc-trưng-tổng-hợp)](#vector-đặc-trưng-tổng-hợp)

[5.5. So khớp đặc trưng và tính độ tương đồng [32](#so-khớp-đặc-trưng-và-tính-độ-tương-đồng)](#so-khớp-đặc-trưng-và-tính-độ-tương-đồng)

[5.6. Xếp hạng kết quả tìm kiếm [32](#xếp-hạng-kết-quả-tìm-kiếm)](#xếp-hạng-kết-quả-tìm-kiếm)

[5.7. Kết quả trung gian của hệ thống [32](#kết-quả-trung-gian-của-hệ-thống)](#kết-quả-trung-gian-của-hệ-thống)

[5.8. Giao diện hệ thống [33](#giao-diện-hệ-thống)](#giao-diện-hệ-thống)

[CHƯƠNG 6: DEMO VÀ ĐÁNH GIÁ HỆ THỐNG [33](#chương-6-demo-và-đánh-giá-hệ-thống)](#chương-6-demo-và-đánh-giá-hệ-thống)

[6.1. Kết quả demo [34](#kết-quả-demo)](#kết-quả-demo)

[6.2. Đánh giá độ chính xác [34](#đánh-giá-độ-chính-xác)](#đánh-giá-độ-chính-xác)

[6.3. Đánh giá tốc độ xử lý ảnh đầu vào và tìm kiếm [34](#đánh-giá-tốc-độ-xử-lý-ảnh-đầu-vào-và-tìm-kiếm)](#đánh-giá-tốc-độ-xử-lý-ảnh-đầu-vào-và-tìm-kiếm)

[6.4. Hạn chế của hệ thống [34](#hạn-chế-của-hệ-thống)](#hạn-chế-của-hệ-thống)

[6.5. Hướng phát triển [34](#hướng-phát-triển)](#hướng-phát-triển)

[KẾT LUẬN [34](#kết-luận)](#kết-luận)

[TÀI LIỆU THAM KHẢO [35](#tài-liệu-tham-khảo)](#tài-liệu-tham-khảo)

[PHỤ LỤC [36](#phụ-lục)](#phụ-lục)

# DANH MỤC HÌNH ẢNH

# DANH MỤC BẢNG BIỂU

# CHƯƠNG 1: GIỚI THIỆU BÀI TOÁN

## 1.1. Mục tiêu đề tài {#mục-tiêu-đề-tài}

Mục tiêu của đề tài là xây dựng một hệ cơ sở dữ liệu dùng để lưu trữ và truy vấn ảnh động vật bốn chân. Trong đó, hệ thống cần cho phép người dùng đưa vào một ảnh động vật bất kỳ (với ràng buộc về kích thước và góc chụp). Hệ thống sau đó sẽ tìm ra những ảnh có nội dung tương tự trong bộ dữ liệu ảnh động vật bốn chân đã xây dựng.

Để thực hiện được điều này, nhóm em đã tập trung vào việc chuẩn bị dữ liệu ảnh phù hợp, lựa chọn các đặc trưng cần thiết để mô tả ảnh, tổ chức lưu trữ dữ liệu một cách hợp lý và xây dựng cơ chế tìm kiếm ảnh giống nhau dựa trên những nội dung đã học trên lớp và tham khảo thêm kiến thức bên ngoài. Bên cạnh đó, nhóm cũng hướng đến việc demo trực quan và đánh giá kết quả tìm kiếm để từ đó nhận xét và kiểm chứng được mức độ phù hợp của thuật toán tìm kiếm và các đặc trưng mà nhóm đã chọn.

Ngoài ra, đề tài này cũng giúp nhóm vận dụng các kiến thức đã học về lưu trữ và truy vấn dữ liệu hình ảnh để xây dựng hệ thống tìm kiếm ảnh tương đồng đáp ứng được yêu cầu của đề bài.

## 1.2. Phạm vi đề tài {#phạm-vi-đề-tài}

Đề tài này nhằm xây dựng một hệ thống tìm kiếm ảnh động vật bốn chân, tập trung vào việc thử nghiệm và mô phỏng khả năng tìm kiếm ảnh tương đồng theo các vector đặc trưng. Cụ thể, mục tiêu chính là phát triển một hệ thống cho phép người dùng truy vấn và tìm kiếm những bức ảnh động vật bốn chân tương tự nhau dựa trên các đặc trưng hình ảnh như kết cấu màu sắc, phân bổ màu sắc và hình dạng,\... Dữ liệu sử dụng là bộ ảnh động vật bốn chân được thu thập và chọn lọc từ nhiều nguồn khác nhau, đảm bảo số lượng và chất lượng ảnh đáp ứng yêu cầu của đề bài.

Đề tài này chỉ xử lý và tìm kiếm ảnh có đối tượng chính là động vật bốn chân, chưa mở rộng sang các đối tượng khác hoặc nhận dạng tổng quát. Ảnh được lưu trong hệ thống là ảnh đã được chọn đồng nhất về kích thước, góc chụp, tư thế, giúp lưu trữ, truy vấn dễ dàng.

Bên cạnh đó, đề tài chủ yếu tập trung vào việc tìm kiếm ảnh tương đồng dựa trên nội dung thay vì nhận dạng chính xác loài động vật. Do đó, kết quả đầu ra của hệ thống là danh sách các ảnh có mức độ tương đồng cao nhất với ảnh đầu vào theo các tiêu chí về màu sắc, hình dạng và các đặc trưng hình ảnh được lựa chọn. Hệ thống không nhằm xác định loài động vật mà chỉ hỗ trợ tìm kiếm các ảnh tương tự dựa trên đặc trưng hình ảnh đầu vào.

## 1.3. Hướng tiếp cận {#hướng-tiếp-cận}

Vì đặc thù của bài toán là tìm kiếm ảnh động vật bốn chân với các ràng buộc: các ảnh cùng kích thước, động vật đều đang đứng và góc chụp ngang..., nhóm em tiếp cận theo hướng xây dựng một hệ thống tìm kiếm ảnh dựa trên các đặc trưng dùng để mô tả con vật trong hình.

Trước hết, nhóm tiến hành thu thập và lựa chọn bộ dữ liệu ảnh động vật bốn chân sao cho phù hợp với yêu cầu của đề tài. Sau đó, các ảnh được chuẩn hóa lại về kích thước và hình thức lưu trữ để đảm bảo tính đồng nhất trong quá trình xử lý.

Tiếp theo, nhóm lựa chọn một số đặc trưng tiêu biểu để biểu diễn ảnh. Các đặc trưng này được dùng để mô tả những khía cạnh khác nhau của ảnh như màu sắc, hình dạng và kết cấu. Việc kết hợp nhiều đặc trưng giúp hệ thống có thể đánh giá ảnh đầu vào một cách toàn diện hơn, từ đó tăng khả năng tìm được những ảnh tương tự chính xác hơn.

Sau khi có dữ liệu đặc trưng, nhóm xây dựng cơ sở dữ liệu để lưu trữ các đặc trưng ảnh và các thông tin liên quan (metadata). Khi người dùng đưa vào một ảnh mới, hệ thống sẽ trích xuất đặc trưng của ảnh đó, so sánh với các ảnh đã lưu trong cơ sở dữ liệu và sắp xếp kết quả theo mức độ tương đồng. Những ảnh giống nhất sẽ được đưa ra đầu tiên để người dùng dễ quan sát và đối chiếu.

Trong quá trình thực hiện, nhóm cũng chú trọng đến việc đánh giá kết quả tìm kiếm để xem hệ thống hoạt động ở mức độ nào, những trường hợp nào cho kết quả tốt và những hạn chế còn tồn tại. Từ đó, nhóm có thể đưa ra nhận xét và đề xuất hướng cải thiện phù hợp.

# CHƯƠNG 2: XÂY DỰNG VÀ CHUẨN HÓA BỘ DỮ LIỆU

## 2.1. Yêu cầu đối với bộ dữ liệu {#yêu-cầu-đối-với-bộ-dữ-liệu}

Bộ dữ liệu ảnh gồm ít nhất 500 files ảnh động vật bốn chân khác nhau, các ảnh có cùng kích thước, vật trong ảnh có cùng tỉ lệ khung hình, tất cả đối tượng trong ảnh đều đang đứng, không di chuyển, và cùng góc chụp ngang.

## 2.2. Thu thập dữ liệu ảnh {#thu-thập-dữ-liệu-ảnh}

Đầu tiên, nhóm đã xem xét, phân tích các loài động vật 4 chân, sau đó tạo nên một danh sách các động vật 4 chân có thể khai thác được các đặc trưng một cách hiệu quả. Sau đó bắt đầu tìm kiếm và thu thập ảnh theo từng loài vật một. Ảnh được thu thập từ 2 nguồn chính là: Kaggle.com và Images.cv.

## 2.3. Phân tích dữ liệu thu thập được {#phân-tích-dữ-liệu-thu-thập-được}

<table>
<colgroup>
<col style="width: 9%" />
<col style="width: 20%" />
<col style="width: 69%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>STT</strong></th>
<th><p><strong>Loài</strong></p>
<p><strong>động vật</strong></p></th>
<th><strong>Đặc điểm ngoại hình</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1</td>
<td><p>Lạc đà (Camel) -</p>
<p>90 ảnh</p></td>
<td><p>Cơ thể dài, có bướu to trên lưng, cổ dài cong, chân dài, lông màu vàng/nâu sáng, mặt hẹp, mũi dài</p>
<p><img src="/media/image.jpg" style="width:2.93917in;height:2.20438in" /></p>
<p>Hình 2.1: Ảnh lạc đà</p></td>
</tr>
<tr class="even">
<td>2</td>
<td><p>Bò</p>
<p>(Cow) -</p>
<p>58 ảnh</p></td>
<td><p>Cơ thể vuông vức, đầu to, sừng dài, lông dày. Lông có các màu nâu, nâu đen, có thể có các vệt trắng</p>
<p><img src="/media/image2.jpg" style="width:3.125in;height:2.26042in" /></p>
<p>Hình 2.2: Ảnh bò</p></td>
</tr>
<tr class="odd">
<td>3</td>
<td>Voi (Elephant) - 75 ảnh</td>
<td><p>Cơ thể khổng lồ vuông vức, vòi dài cong, tai to, chân to, da dày, lông thưa màu xám</p>
<p><img src="/media/image3.jpg" style="width:3.10276in;height:2.06263in" /></p>
<p>Hình 2.3: Ảnh voi</p></td>
</tr>
<tr class="even">
<td>4</td>
<td>Hươu cao cổ (Giraffe) - 185 ảnh</td>
<td><p>Cổ rất dài, cơ thể gầy, chân dài, đầu nhỏ, lông vàng sáng với vệt nâu/đen tạo mô tả hình lục giác</p>
<p><img src="/media/image4.jpg" style="width:1.90896in;height:2.85938in" /></p>
<p>Hình 2.4: Ảnh huơu cao cổ</p></td>
</tr>
<tr class="odd">
<td>5</td>
<td>Chó Husky – 39 ảnh</td>
<td><p>Cơ thể có kích thước trung bình, lông màu trắng đen, lông hai lớp, mặt có vệt đen quanh mắt</p>
<p><img src="/media/image5.jpg" style="width:2.73958in;height:1.98958in" /></p>
<p>Hình 2.5: Ảnh chó Husky</p></td>
</tr>
<tr class="even">
<td>6</td>
<td>Sư tử (Lion) - 50 ảnh</td>
<td><p>Đầu to, bờm dài quanh mặt (ở con đực), lông vàng/cam, cơ thể cơ bắp, bộ lông sư tử có mật độ cao tạo halo quanh đầu</p>
<p><img src="/media/image6.jpg" style="width:2.86458in;height:1.90625in" /></p>
<p>Hình 2.6: Ảnh sư tử</p></td>
</tr>
<tr class="odd">
<td>7</td>
<td>Lợn (Pig) - 45 ảnh</td>
<td><p>Cơ thể ngắn vuông vức, da hồng, mặt dài với mũi to tròn hơi lồi, lông hơi dài, tai nhỏ đứng, chân ngắn to</p>
<p><img src="/media/image7.jpg" style="width:2.78125in;height:1.96875in" /></p>
<p>Hình 2.7: Ảnh lợn</p></td>
</tr>
<tr class="even">
<td>8</td>
<td><p>Tê giác (Rhino) -</p>
<p>52 ảnh</p></td>
<td><p>Cơ thể to khổng lồ, da xám dày với nếp gấp/vết rãnh rõ rệt, sừng to ở mũi, chân to, lông thưa.</p>
<p><img src="/media/image8.jpg" style="width:3.04382in;height:1.80595in" /></p>
<p>Hình 2.8: Ảnh tê giác</p></td>
</tr>
<tr class="odd">
<td>9</td>
<td>Cừu (Sheep) - 60 ảnh</td>
<td><p>Lông xoăn dày phủ toàn bộ cơ thể, đầu nhỏ màu đen, tai nhỏ, cơ thể hình bầu dục tròn, lông thường màu trắng hoặc nâu sáng</p>
<p><img src="/media/image9.jpg" style="width:2.8365in;height:2.12737in" /></p>
<p>Hình 2.9: Ảnh cừu</p></td>
</tr>
<tr class="even">
<td>10</td>
<td>Hổ (Tiger) - 156 ảnh</td>
<td><p>Đầu to, sọc đen rõ rệt trên nền cam/cam sáng (đặc điểm nổi bật nhất), vệt sọc đối xứng qua mặt, cơ thể cơ bắp, lông dài</p>
<p><img src="/media/imagea.jpg" style="width:3.18229in;height:1.79004in" /></p>
<p>Hình 2.10: Ảnh hổ</p></td>
</tr>
<tr class="odd">
<td>11</td>
<td><p>Ngựa vằn (Zebra) -</p>
<p>66 ảnh</p></td>
<td><p>Vệt đen trắng toàn bộ cơ thể, sọc song song hoặc hình chữ V, đầu nhôn, cồng dài, chân dài như ngựa</p>
<p><img src="/media/imageb.jpg" style="width:2.6875in;height:1.92689in" /></p>
<p>Hình 2.11: Ảnh ngựa vằn</p></td>
</tr>
</tbody>
</table>

Vậy tổng cộng nhóm đã thu thập được bộ dữ liệu gồm ***876*** ảnh động vật 4 chân.

## 2.4. Tiền xử lý ảnh {#tiền-xử-lý-ảnh}

Vì hình ảnh được nhóm sưu tầm và tải về từ nhiều nguồn, vì vậy xử lý hình ảnh là một bước thiết yếu trước khi đưa ảnh vào pipline trích xuất đặc trưng và tìm kiếm. Việc xử lý hình ảnh sẽ giúp cho dữ liệu đầu vào loại bỏ được những nhiễu không mong muốn (ví dụ như màu nền, màu trời hoặc cây cối\...).

### 2.4.1. Tổng quan về các công cụ sẽ sử dụng {#tổng-quan-về-các-công-cụ-sẽ-sử-dụng}

Vì trong dự án này nhóm tập trung vào xây dựng bộ đặc trưng cho ảnh, vì vậy nhóm sẽ không giải thích quá chi tiết hoặc đi quá sâu vào các công cụ hỗ trợ cho quá trình tiền xử lý mà chỉ cung cấp khái niệm cũng như mục đích sử dụng của từng công cụ trong dự án.

#### a) YOLO

YOLO (You Only Look Once) là mô hình học sâu dùng trong bài toán phát hiện đối tượng trong ảnh theo thời gian thực. Mô hình cho phép xác định vị trí và loại đối tượng xuất hiện trong ảnh thông qua các bounding box và nhãn tương ứng.

Trong đề tài này, YOLO được sử dụng để xác định vị trí của động vật bốn chân trong ảnh đầu vào. Sau khi phát hiện đối tượng, hệ thống tiến hành cắt vùng chứa đối tượng nhằm hỗ trợ bước xóa nền bằng thư viện ***rembg***.

YOLO có ưu điểm:

Tốc độ xử lý nhanh.

Khả năng phát hiện đối tượng tốt.

Hoạt động hiệu quả trên nhiều loại ảnh khác nhau.

Phù hợp cho bước tiền xử lý dữ liệu ảnh.

#### b) Thư viện OpenCV

OpenCV (Open Source Computer Vision Library) là thư viện mã nguồn mở phổ biến trong lĩnh vực xử lý ảnh và thị giác máy tính. Thư viện cung cấp nhiều hàm hỗ trợ thao tác với ảnh, video và các thuật toán xử lý ảnh cơ bản.

Trong đề tài này, OpenCV được sử dụng cho các tác vụ:

Đọc và ghi dữ liệu ảnh.

Thay đổi kích thước ảnh.

Chuyển đổi không gian màu.

Hỗ trợ trích xuất đặc trưng ảnh.

Hiển thị và xử lý ảnh trung gian trong quá trình thực nghiệm.

OpenCV có ưu điểm:

Tốc độ xử lý cao.

Hỗ trợ nhiều thuật toán xử lý ảnh.

Dễ tích hợp với Python.

Phù hợp với các hệ thống xử lý ảnh thực tế.

#### c) Thư viện **remgb**

***rembg*** là thư viện hỗ trợ tách nền ảnh dựa trên mô hình học sâu. Thư viện cho phép loại bỏ nền phía sau đối tượng và giữ lại vùng ảnh chính chứa đối tượng cần xử lý.

Trong đề tài này, ***rembg*** được sử dụng để loại bỏ nền của ảnh động vật trước khi thực hiện trích xuất đặc trưng. Việc tách nền giúp hệ thống tập trung nhiều hơn vào đặc điểm của đối tượng chính thay vì các thành phần môi trường xung quanh.

Một hàm xóa nền hình ảnh được triển khai như sau:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><p>output_bytes = remove(</p>
<p>input_bytes,</p>
<p>session=session,</p>
<p>alpha_matting=True,</p>
<p>alpha_matting_foreground_threshold=240,</p>
<p>alpha_matting_background_threshold=10,</p>
<p>alpha_matting_erode_size=10</p>
<p>)</p></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Trong đó:

alpha_matting_foreground_threshold: Ngưỡng xác định vùng chắc chắn thuộc đối tượng, càng cao càng nghiêm ngặt

alpha_matting_background_threshold: Ngưỡng xác định vùng chắc chắn là nền, càng thấp thì những pixel có xác xuất là nền càng dễ bị loại bỏ

Việc sử dụng ***rembg*** giúp:

Giảm nhiễu từ nền ảnh.

Tăng độ ổn định của đặc trưng ảnh.

Hỗ trợ quá trình so sánh ảnh đạt kết quả tốt hơn.

Cải thiện độ chính xác trong tìm kiếm ảnh tương đồng.

#### c) Google Colab

Google Colab là môi trường lập trình trực tuyến do Google Colab cung cấp, cho phép thực thi mã Python trực tiếp trên nền tảng điện toán đám mây mà không cần cài đặt môi trường cục bộ. Colab hỗ trợ GPU và tích hợp sẵn nhiều thư viện phục vụ cho học máy, xử lý ảnh và phân tích dữ liệu.

Trong đề tài này, Google Colab được sử dụng làm môi trường chính để:

Thực hiện tiền xử lý dữ liệu ảnh.

Thực hiện tách nền bằng rembg.

Ưu điểm của Google Colab:

Hỗ trợ GPU, giúp tăng tốc độ xử lý.

Dễ chia sẻ và làm việc nhóm.

### 2.4.2. Quy trình tiền xử lý hình ảnh đầu vào {#quy-trình-tiền-xử-lý-hình-ảnh-đầu-vào}

Cụ thể, ảnh thô trong thư mục ***raw_images*** được nhóm em xử lý theo quy trình sau:

Bước 1: sử dụng YOLO để xác định vị trí con vật trong khung hình, sau đó cắt ảnh này ra để chuẩn bị cho bước tiếp theo.

![](/media/image3.png){width="4.385416666666667in" height="2.1244531933508313in"}

Hình 2.12: Kết quả cắt ảnh của YOLO

Bước 2: từ thư mục ảnh đã được cắt ra, sử dụng thư viện *rembg* để tách lấy đối tượng từ trong hình.

![](/media/image4.png){width="4.53125in" height="2.1950995188101485in"}

Hình 2.13. Đối tượng sau khi được tách nền

Bước 3: để chuẩn hóa kích thước hình ảnh, trước tiên, hệ thống lấy chiều cao và chiều rộng ban đầu của ảnh đã được cắt, sau đó tính hệ số co giãn phù hợp dựa trên kích thước mục tiêu. Ảnh được thay đổi kích thước theo cùng một tỉ lệ để tránh hiện tượng méo hình.

> Các công thức được sử dụng để resize ảnh mà không bị méo
>
> $$\rightarrow \ $$Công thức tính hệ số kích cỡ: $$s\, = \,\min\left( \frac{t_{w}}{w},\,\frac{t_{h}}{h} \right)$$
>
> Trong đó:

s là hệ số kích cỡ

$$\frac{t_{w}}{w}$$ là tỉ lệ co giãn theo chiều rộng

$$\frac{t_{h}}{h}$$ là tỉ lệ co giãn theo chiều dài

s lấy giá trị nhỏ hơn để đảm bảo ảnh sau resize không vượt quá kích thước khung chuẩn

> $$\rightarrow \ $$Ảnh sau đó được phóng to và thu nhỏ theo công thức:
>
> w\' = \[w x s\]
>
> h\' = \[h x s\]

![](/media/image5.png){width="4.604166666666667in" height="2.230423228346457in"}

Hình 2.14: Các hình ảnh sau khi đi qua pipline tiền xử lý

Nhờ tiền xử lý, dữ liệu đầu vào trở nên sạch và nhất quán hơn, từ đó cải thiện chất lượng trích xuất đặc trưng và tăng độ tin cậy cho kết quả tìm kiếm ảnh tương đồng.

## 2.5. Tổ chức lưu trữ dữ liệu ảnh {#tổ-chức-lưu-trữ-dữ-liệu-ảnh}

Sau khi ảnh đã được tiền xử lý và chuẩn hóa, dữ liệu được tổ chức lưu trữ theo hướng dễ quản lý và thuận tiện cho truy vấn.

Để dễ quản lý, tập ảnh động vật bốn chân được tổ chức theo cấu trúc thư mục rõ ràng. Các ảnh được sắp xếp thành các thư mục theo loài hoặc theo nhóm, mỗi file ảnh được đặt tên theo quy tắc thống nhất để dễ theo dõi và truy xuất.

Ví dụ, một ảnh con hổ có thể được lưu tại data/tiger/tiger_001.jpg, một ảnh con sư tử tại data/lion/lion_005.jpg, v.v.

![](/media/image6.png){width="2.4293482064741907in" height="4.125in"}

Hình 2.15: Ảnh sau khi xử lý được tải về và lưu lại máy local

Cách tổ chức này giúp việc quản lý dữ liệu trở nên rõ ràng và dễ dàng hơn, đồng thời cũng tăng tốc độ truy vấn do ảnh được lưu trực tiếp trên máy demo.

Như vậy, tổ chức lưu trữ ảnh hợp lý không chỉ giúp nhóm quản lý dữ liệu mà còn tạo điều kiện thuận tiện cho các bước xử lý sau.

## 2.6. Tổng kết chương {#tổng-kết-chương}

Trong chương 2 này, nhóm đã trình bày các bước nền tảng để chuẩn bị dữ liệu cho bài toán tìm kiếm ảnh động vật bốn chân. Trọng tâm của chương là các nội dung: tiền xử lý ảnh để làm sạch dữ liệu và tạo sự đồng nhất, sau đó tổ chức lưu trữ dữ liệu theo hướng phục vụ truy vấn hiệu quả.

Những bước này là cơ sở quan trọng để hệ thống hoạt động ổn định ở các giai đoạn sau, đặc biệt là khi trích xuất đặc trưng và so sánh độ tương đồng giữa các ảnh. Từ nền tảng đã xây dựng ở chương này, chương tiếp theo sẽ đi vào lựa chọn các đặc trưng cho hệ thống tìm kiếm ảnh động vật bốn chân.

# CHƯƠNG 3: TRÍCH XUẤT ĐẶC TRƯNG HÌNH ẢNH

## 3.1. Tổng quan về đặc trưng của bộ dữ liệu đã chuẩn bị {#tổng-quan-về-đặc-trưng-của-bộ-dữ-liệu-đã-chuẩn-bị}

Bộ dữ liệu ảnh động vật bốn chân có các đặc điểm khác nhau về:

- **Màu sắc**: Các loài có màu sắc đặc trưng khác nhau (e.g., Hổ: sọc cam đen, Bò: nâu/đen, Ngựa vằn: đen trắng)
- **Hình dạng**: Mỗi loài có biên dáng khác nhau (e.g., Voi: thân to chân cột, Hươu cao cổ: cổ dài, Cừu: tròn bầu dục)
- **Kết cấu**: Lông/da của các loài có texture khác nhau (e.g., Tiger: lông trơn có sọc, Cừu: lông xoăn dày)

Đề tài tập trung vào việc chọn lựa các đặc trưng có giá trị cao để phân biệt các loài động vật bốn chân.

## 3.2. Danh sách các đặc trưng và lựa chọn đặc trưng {#danh-sách-các-đặc-trưng-và-lựa-chọn-đặc-trưng}

Nhóm chọn lựa **sáu nhóm đặc trưng chính** để mô tả toàn diện các ảnh động vật:

| **Loại đặc trưng** | **Số chiều** | **Phương pháp** | **Chuẩn hóa** | **Độ đo khoảng cách** | **Giá trị thông tin** |
|---|---|---|---|---|---|
| Color Moments | 9 | Circular mean, std, skewness (H); mean, std, skewness (S,V) | RobustScaler | L2 | Màu chủ đạo & phân bố sáng |
| HSV Color Histogram | 128 | Histogram 3D (12×4×4) trong không gian HSV có mặt nạ | L1-normalize | Chi-Squared | Phổ màu toàn cục, bất biến hình học |
| Uniform LBP (uLBP) | 56 | LBP P=8, R=1 trên kênh V, 56 uniform patterns | L1-normalize | L2 | Kết cấu bề mặt lông/da |
| Hu Moments | 7 | Hu Moments + Solidity, Extent, Compactness | Log transform | L2 | Hình dạng bao quát |
| HOG (với PCA) | 64 | HOG 9×9 cells, 9 bins, PCA giảm 576D→64D | RobustScaler | L2 | Gradient cục bộ - chi tiết cấu trúc |
| Color Moments (bổ sung) | 9 | Ba moments thống kê trên HSV | RobustScaler | L2 | Phân bố màu chi tiết |

### Lý do lựa chọn các đặc trưng

**1. Color Moments & HSV Histogram**
- Các loài động vật có màu sắc đặc trưng nổi bật (Hổ: cam-đen, Giraffe: vàng-nâu, Bò: nâu-đen)
- Kết hợp màu sắc toàn cục (histogram) và phân bố sáng (moments) giúp phân biệt hiệu quả
- Bất biến với phép biến đổi hình học (tịnh tiến, xoay nhỏ)

**2. Uniform LBP**
- Mô tả kết cấu bề mặt lông/da của động vật
- Tiger, Leopard có kết cấu sọc/đốm rõ rệt → LBP có giá trị thông tin cao
- Cừu, Giraffe có họa tiết đặc trưng → dễ phân biệt bằng LBP
- Giảm chiều từ 256D → 56D tránh overfitting, giữ thông tin kết cấu quan trọng

**3. Hu Moments**
- Mô tả hình dạng bao quát (silhouette) độc lập với màu sắc
- Bất biến với tịnh tiến, quay, và tỷ lệ – phù hợp khi con vật ở các vị trí khác nhau
- Voi (thân to), Hươu cao cổ (cổ dài), Kangaroo (đứng hai chân) dễ phân biệt
- Chỉ 7 chiều nên dễ tích hợp với các đặc trưng khác

**4. HOG (Histogram of Oriented Gradients)**
- Mô tả phân bố hướng gradient – thông tin cấu trúc cục bộ, đường biên, cạnh
- Bổ sung thông tin chi tiết về hình dạng cục bộ mà Hu Moments không thể hiện
- Giảm chiều bằng PCA (576D → 64D) để giảm tính dư thừa mà giữ 95%+ phương sai
- Kết hợp tốt với Color features và Texture features

## 3.7. Tổng kết chương {#tổng-kết-chương-1}

Chương 3 đã trình bày các đặc trưng chính được lựa chọn để mô tả ảnh động vật bốn chân. Sáu nhóm đặc trưng (Color Moments, HSV Histogram, Uniform LBP, Hu Moments, HOG) được kết hợp để tạo ra biểu diễn đầy đủ từ nhiều góc độ:

- **Màu sắc**: Color Moments (phân bố) + HSV Histogram (phổ)
- **Hình dạng**: Hu Moments (bao quát) + HOG (chi tiết cục bộ)
- **Kết cấu**: Uniform LBP (kết cấu bề mặt)

Việc chọn lựa này đảm bảo hệ thống có khả năng phân biệt tốt các loài động vật dựa trên đặc điểm ngoại hình của chúng, từ đó cải thiện độ chính xác của tìm kiếm ảnh tương đồng.

# CHƯƠNG 4: XÂY DỰNG CƠ SỞ DỮ LIỆU ĐẶC TRƯNG

## 4.1. Yêu cầu lưu trữ dữ liệu đặc trưng {#yêu-cầu-lưu-trữ-dữ-liệu-đặc-trưng}

Sau khi hoàn thành bước trích xuất đặc trưng, hệ thống cần một giải pháp lưu trữ có khả năng: lưu trữ vector nhiều chiều, thực hiện tìm kiếm theo khoảng cách vector ngay tại tầng cơ sở dữ liệu, kết hợp tìm kiếm vector với lọc metadata, và dễ dàng mở rộng khi bộ dữ liệu tăng thêm.

Dựa trên các yêu cầu đó, nhóm lựa chọn PostgreSQL kết hợp với phần mở rộng pgvector làm hệ thống lưu trữ đặc trưng cho hệ thống.

Pgvector là phần mở rộng chính thức của PostgreSQL, cho phép lưu trữ và thực hiện các phép tính tương đồng trực tiếp trên các vector số thực nhiều chiều. Với pgvector, các phép tính khoảng cách như L2 hay Cosine similarity có thể được thực thi ngay bên trong cơ sở dữ liệu.

## 4.2. Cấu trúc lưu trữ đặc trưng ảnh trong cơ sở dữ liệu {#cấu-trúc-lưu-trữ-đặc-trưng-ảnh-trong-cơ-sở-dữ-liệu}

Cơ sở dữ liệu sử dụng một bảng chính là *image_feature* để lưu trữ toàn bộ thông tin đặc trưng của các ảnh trong bộ dữ liệu. Bảng được thiết kế với các cột như sau:

| **STT** | **Cột**            | **Kiểu dữ liệu**   | **Mô tả**                                |
|---------|--------------------|--------------------|------------------------------------------|
| 1       | id                 | SERIAL PRIMARY KEY | Định danh duy nhất cho mỗi bản ghi       |
| 2       | image_path         | TEXT               | Đường dẫn tương đối đến tệp ảnh          |
| 3       | label              | TEXT               | Nhãn loài động vật                       |
| 4       | lbp_hist           | vector(10)         | Vector đặc trưng LBP Histogram           |
| 5       | hu_moments         | vector(7)          | Vector đặc trưng Hu Moments              |
| 6       | hog_features       | vector(3780)       | Vector đặc trưng HOG                     |
| 7       | color_hist         | vector(128)        | Vector đặc trưng HSV Color Histogram     |
| 8       | spatial_color_hist | vector(512)        | Vector đặc trưng Spatial Color Histogram |
| 9       | color_moments      | vector(9)          | Vector đặc trưng Color Moments           |
| 10      | created_at         | TIMESTAMP          | Thời điểm bản ghi được thêm vào          |

Mỗi cột đặc trưng sử dụng kiểu dữ liệu vector(n) của *pgvector*, trong đó n là số chiều cố định tương ứng với từng nhóm đặc trưng.

**4.3 Lưu trữ vector đặc trưng**

Trước khi hệ thống có thể thực hiện tìm kiếm, toàn bộ bộ dữ liệu ảnh cần được xử lý qua pipeline trích xuất đặc trưng và kết quả được lưu vào cơ sở dữ liệu. Quy trình này được thực hiện một lần duy nhất trong giai đoạn offline thông qua script trong file *insert_data.py*

Quy trình nạp dữ liệu được thực hiện theo các bước sau:

Bước 1: Duyệt qua toàn bộ cấu trúc thư mục dữ liệu ảnh theo dạng *data/{label}/{filename}*. Nhãn loài động vật được xác định tự động từ tên thư mục chứa ảnh.

Bước 2: Với mỗi ảnh, hệ thống gọi pipeline trích xuất đặc trưng để tính toán đồng thời sáu nhóm vector đặc trưng theo thứ tự được định nghĩa trong hằng số FEATURE_ORDER.

Bước 3: Các vector đặc trưng cùng với metadata của ảnh (đường dẫn, nhãn) được đóng gói thành một bản ghi và chèn vào bảng *image_features* thông qua câu lệnh INSERT.

Bước 4: Sau khi hoàn tất, cơ sở dữ liệu chứa toàn bộ đặc trưng của 876 ảnh, chuẩn bị cho giai đoạn tìm kiếm.

## 4.4. Cơ chế truy vấn dữ liệu {#cơ-chế-truy-vấn-dữ-liệu}

#### **4.4.1. Độ đo khoảng cách** {#độ-đo-khoảng-cách}

Để đánh giá mức độ tương đồng giữa hai ảnh, hệ thống sử dụng khoảng cách giữa các vector đặc trưng tương ứng. Hệ thống sử dụng hai độ đo khoảng cách chính:

Khoảng cách L2**:** Đây là độ đo mặc định trong hệ thống, được ký hiệu bằng toán tử \<-\> trong pgvector. Khoảng cách L2 giữa hai vector u và v được tính theo công thức:

$$d_{L2}(u,v) = \sqrt{\sum_{\, i = 1}^{\, n}\left( u_{i} - v_{i} \right)}$$

Độ tương đồng cosine: Được ký hiệu bằng toán tử \<=\> trong pgvector. Thay vì đo khoảng cách tuyệt đối, độ đo này tính góc giữa hai vector theo công thức:

cosine_distance$$(u,v)\, = \, 1\, - \,\frac{u.v}{\,\,|u|.|v|}$$

Cosine similarity phù hợp khi hướng của vector quan trọng hơn độ lớn, chẳng hạn với các đặc trưng dạng phân bố tần số như histogram.

Độ đo được sử dụng trong quá trình truy vấn của hệ thống được cấu hình thông qua tham số SEARCH_METRIC trong tệp *src/config/setting.py*, với giá trị mặc định là 'l2'.

#### **4.4.2. Cơ chế truy vấn có trọng số** {#cơ-chế-truy-vấn-có-trọng-số}

Hệ thống không thực hiện tìm kiếm dựa trên một vector đặc trưng duy nhất mà kết hợp đồng thời nhiều nhóm đặc trưng với các trọng số khác nhau. Mỗi nhóm đặc trưng đóng góp vào điểm tương đồng tổng thể theo trọng số riêng, được định nghĩa trong hệ thống như sau:

| **Nhóm đặc trưng**      | **Trọng số mặc định** |
|-------------------------|-----------------------|
| LBP Histogram           | 0.25                  |
| Hu Moments              | 0.03                  |
| HOG Features            | 0.30                  |
| Color Histogram         | 0.07                  |
| Spatial Color Histogram | 0.20                  |
| Color Moments           | 0.15                  |

Điểm tổng hợp cuối cùng được tính là tổ hợp có trọng số của các khoảng cách thành phần, trong đó ảnh có điểm tổng hợp nhỏ nhất (khoảng cách gần nhất) được xếp hạng cao nhất.

Cơ chế tính trọng số động tại thời điểm truy vấn được xử lý trong hàm \_build_runtime_weights() cho phép tùy chỉnh linh hoạt mà không cần thay đổi dữ liệu đã lưu trong cơ sở dữ liệu:

![](/media/image7.png){width="5.354166666666667in" height="3.1041666666666665in"}

#### **4.4.3. Cơ chế fallback** {#cơ-chế-fallback}

Hệ thống có một cơ chế fallback được triển khai, cụ thể như sau: Nếu truy vấn với độ đo L2 không trả về kết quả (do dữ liệu thưa hoặc các điều kiện bất thường), hệ thống tự động thực hiện lại truy vấn với độ đo cosine. Cơ chế này được điều khiển bởi các tham số SEARCH_ENABLE_FALLBACK và SEARCH_FALLBACK_METRIC

![](/media/image8.png){width="5.354166666666667in" height="1.4895833333333333in"}![](/media/image9.png){width="5.354166666666667in" height="0.78125in"}

## 4.5. Quy trình tìm kiếm ảnh tương đồng {#quy-trình-tìm-kiếm-ảnh-tương-đồng}

Quy trình tìm kiếm ảnh tương đồng trong hệ thống diễn ra theo một chuỗi các bước, từ khi nhận ảnh đầu vào cho đến khi trả về danh sách kết quả:

Bước 1 - Chuẩn hóa ảnh truy vấn: Ảnh đầu vào từ người dùng được đưa qua pipeline tiền xử lý: phát hiện đối tượng bằng YOLO, xóa nền bằng rembg và resize về kích thước chuẩn 224×224 pixel. Bước này đảm bảo ảnh truy vấn được xử lý trong cùng điều kiện với dữ liệu đã lưu trong cơ sở dữ liệu.

Bước 2 - Trích xuất đặc trưng ảnh truy vấn. Sáu nhóm đặc trưng được trích xuất từ ảnh truy vấn theo đúng thứ tự FEATURE_ORDER, tạo ra sáu vector đặc trưng tương ứng.

Bước 3 - Xây dựng vector truy vấn có trọng số. Dựa trên cấu hình trọng số hiện tại, hàm build_runtime_weights() tính toán và tổng hợp thành vector truy vấn đã được cân chỉnh trọng số.

![](/media/imagea.png){width="5.354166666666667in" height="3.1458333333333335in"}

Bước 4 - Truy vấn cơ sở dữ liệu. Câu lệnh SQL được gửi đến PostgreSQL, sử dụng toán tử khoảng cách của pgvector để tính độ tương đồng giữa vector truy vấn và toàn bộ bản ghi trong bảng *image_features*. Kết quả được sắp xếp tăng dần theo khoảng cách.

Bước 5 - Trả về kết quả Top-K. Hệ thống chọn ra K ảnh có khoảng cách nhỏ nhất (mặc định K = 5, cấu hình qua SEARCH_TOP_K) và trả về danh sách kết quả bao gồm đường dẫn ảnh, nhãn loài và điểm khoảng cách tương ứng.

Bước 6 - Kích hoạt fallback nếu cần. Nếu bước 4 không trả về kết quả nào, hệ thống tự động lặp lại từ bước 4 với độ đo cosine.

## 4.6. Tổng kết chương {#tổng-kết-chương-2}

Chương 4 đã trình bày việc xây dựng lớp cơ sở dữ liệu đặc trưng với PostgreSQL + pgvector, bao gồm thiết kế bảng lưu trữ sáu nhóm vector đặc trưng, quy trình nạp dữ liệu offline cho 876 ảnh, cơ chế truy vấn có trọng số và cơ chế fallback. Đây là thành phần kết nối trực tiếp giữa quá trình trích xuất đặc trưng ở chương 3 và hệ thống tìm kiếm sẽ được trình bày trong chương 5

# CHƯƠNG 5: XÂY DỰNG HỆ THỐNG TÌM KIẾM ẢNH

## 5.1. Kiến trúc tổng thể hệ thống {#kiến-trúc-tổng-thể-hệ-thống}

Hệ thống được thiết kế theo kiến trúc hai giai đoạn: Offline và Online. Cách tiếp cận này cho phép tách biệt giữa quá trình xây dựng kho dữ liệu đặc trưng và quá trình truy vấn trực tuyến của người dùng.

### 1. Giai đoạn Offline  {#giai-đoạn-offline}

Ở giai đoạn này, hệ thống xử lý toàn bộ tập ảnh mẫu trước khi đưa vào khai thác. Mỗi ảnh trong bộ dữ liệu lần lượt trải qua các bước:

Thu thập và chuẩn hóa dữ liệu ảnh

Tiền xử lý ảnh

Trích xuất đặc trưng

Lưu vector đặc trưng vào cơ sở dữ liệu

Mục đích của giai đoạn này là tạo ra kho dữ liệu đặc trưng để phục vụ so khớp nhanh trong quá trình truy vấn. Quy trình xử lý offline gồm:

Thu thập ảnh → Tiền xử lý → Trích xuất đặc trưng → Lưu vào cơ sở dữ liệu đặc trưng

2\. Giai đoạn Online

Khi người dùng cung cấp ảnh truy vấn, hệ thống thực hiện một chuỗi xử lý tương tự như bộ dữ liệu mẫu nhằm đảm bảo tính nhất quán.

Quy trình bao gồm:

Nhận ảnh truy vấn từ người dùng

Tiền xử lý ảnh

Trích xuất vector đặc trưng

So khớp với các vector trong cơ sở dữ liệu

Xếp hạng và hiển thị kết quả

Nhờ việc đặc trưng của dữ liệu mẫu đã được tính toán sẵn từ giai đoạn offline, giai đoạn online chỉ cần xử lý ảnh truy vấn và thực hiện tìm kiếm, do đó thời gian phản hồi được giảm đáng kể.

## 5.2. Sơ đồ khối hệ thống {#sơ-đồ-khối-hệ-thống}

Toàn bộ hệ thống có thể biểu diễn bằng sơ đồ khối như sau:

![](/media/imageb.png){width="5.354166666666667in" height="1.6770833333333333in"}

1\. Input Image: Là ảnh đầu vào do người dùng cung cấp. Đây là ảnh truy vấn mà hệ thống cần thực hiện tìm kiếm tương đồng.

### 2. Preprocessing: Thực hiện các bước tiền xử lý để chuẩn hóa ảnh trước khi trích xuất đặc trưng, bao gồm: {#preprocessing-thực-hiện-các-bước-tiền-xử-lý-để-chuẩn-hóa-ảnh-trước-khi-trích-xuất-đặc-trưng-bao-gồm}

Phát hiện đối tượng chính

Loại bỏ nền

Chuẩn hóa kích thước

3\. Feature Extraction: Trích xuất các đặc trưng thị giác từ ảnh, bao gồm:

Màu sắc

Hình dạng

Kết cấu

Biên dạng

$$\rightarrow \ $$Kết quả của bước này là vector đặc trưng số học của ảnh truy vấn.

### 4. Similarity Matching: Tính toán mức độ tương đồng giữa vector truy vấn và các vector lưu trong cơ sở dữ liệu. {#similarity-matching-tính-toán-mức-độ-tương-đồng-giữa-vector-truy-vấn-và-các-vector-lưu-trong-cơ-sở-dữ-liệu.}

### 5. Feature Database: Lưu trữ các vector đặc trưng đã được xây dựng từ giai đoạn offline. {#feature-database-lưu-trữ-các-vector-đặc-trưng-đã-được-xây-dựng-từ-giai-đoạn-offline.}

### 6. Output Ranked Images: Trả về danh sách các ảnh tương tự nhất theo thứ tự xếp hạng. {#output-ranked-images-trả-về-danh-sách-các-ảnh-tương-tự-nhất-theo-thứ-tự-xếp-hạng.}

## **5.3. Quy trình xử lý ảnh truy vấn** {#quy-trình-xử-lý-ảnh-truy-vấn}

Ảnh truy vấn từ người dùng phải được xử lý theo cùng một pipeline như tập dữ liệu mẫu, nhằm đảm bảo rằng vector đặc trưng của ảnh truy vấn và vector trong cơ sở dữ liệu được xây dựng trong các điều kiện như nhau. Quá trình xử lý bao gồm:

1\. Phát hiện đối tượng

Bước đầu tiên là xác định vùng chứa đối tượng chính trong ảnh. Trong bài toán này, hệ thống sử dụng YOLO để phát hiện vị trí con vật.

YOLO cho phép xác định nhanh vùng chứa đối tượng bằng hộp bao. Sau khi phát hiện, ảnh được cắt theo vùng chứa đối tượng nhằm loại bỏ các vùng không liên quan.

Việc chỉ tập trung vào vùng đối tượng giúp giảm ảnh hưởng của hậu cảnh và tăng chất lượng đặc trưng.

2\. Xóa nền

Sau khi cắt đối tượng, hệ thống tiếp tục sử dụng rembg để loại bỏ nền.

Mục đích của bước này là:

Giảm nhiễu do các yếu tố ngoại cảnh

Tăng tính ổn định của đặc trưng màu và kết cấu

Làm nổi bật đối tượng chính

Kết quả thu được là ảnh foreground chứa chủ yếu phần đối tượng.

3\. Chuẩn hóa kích thước

Do ảnh đầu vào có thể có kích thước khác nhau, hệ thống cần chuẩn hóa về cùng một kích thước đầu vào cố định.

Trong hệ thống của nhóm, ảnh được resize về kích thước: 224×224

Quá trình thay đổi kích thước cần đảm bảo giữ nguyên tỷ lệ ảnh để hạn chế méo hình. Trong trường hợp cần thiết, ảnh được thêm padding để bù vùng trống.

Việc chuẩn hóa giúp:

Thống nhất kích thước dữ liệu đầu vào

Đảm bảo tính nhất quán khi trích xuất đặc trưng

Đơn giản hóa quá trình xử lý

## **5.4. Trích xuất đặc trưng ảnh đầu vào** {#trích-xuất-đặc-trưng-ảnh-đầu-vào}

Sau bước tiền xử lý, hệ thống tiến hành trích xuất đồng thời nhiều nhóm đặc trưng để tạo ra biểu diễn đầy đủ cho ảnh truy vấn. Quy trình này đảm bảo ảnh truy vấn được xử lý hoàn toàn giống với các ảnh trong cơ sở dữ liệu.

### 5.4.1 Đặc trưng màu sắc {#đặc-trưng-màu-sắc}

Hệ thống sử dụng hai đặc trưng màu sắc: Color Moments và HSV Color Histogram.

#### 5.4.1.1 Color Moments

**Khái niệm**: Color Moments là phương pháp mô tả phân bố màu sắc của ảnh dựa trên các đặc trưng thống kê. Trong không gian màu HSV, nhóm sử dụng thống kê tuyến tính cho kênh Saturation (S) và Value (V), và thống kê vòng (circular statistics) cho kênh Hue (H).

**Ba moment được sử dụng**:

1. **Moment bậc 1 - Mean (Trung bình)**:
   $$\mu_c = \frac{1}{N} \sum_{j=1}^{N} p_j(c)$$
   
   - $c$: Kênh màu đang xét (H, S, hoặc V)
   - $p_j(c)$: Giá trị cường độ của pixel tại kênh màu
   - $N$: Tổng số điểm ảnh
   
   **Ý nghĩa**: Mean cao cho biết ảnh sáng, mean thấp cho thấy ảnh tối. Với S channel, mean cao chỉ ra màu sắc rực rỡ, thấp cho thấy ảnh xỉn/xám.

2. **Moment bậc 2 - Standard Deviation (Độ lệch chuẩn)**:
   $$\sigma_c = \sqrt{\frac{1}{N} \sum_{j=1}^{N} (p_j(c) - \mu_c)^2}$$
   
   **Ý nghĩa**: Đo lường sự phân tán màu sắc. Std thấp → độ bão hòa gần nhau; std cao → có biến động mạnh về độ sáng/bão hòa. Giúp phân biệt các vùng ảnh có cùng độ sáng trung bình nhưng phân bố khác nhau.

3. **Moment bậc 3 - Skewness (Độ lệch)**:
   $$s_c = \sqrt[3]{\frac{1}{N} \sum_{j=1}^{N} (p_j(c) - \mu_c)^3}$$
   
   **Ý nghĩa**: Mô tả tính bất đối xứng của phân phối. Giúp phân biệt các vùng có cùng sáng trung bình nhưng phân bố điểm sáng/tối khác nhau.

**Xử lý đặc biệt cho kênh Hue**:

Vì Hue là giá trị góc (vòng tròn màu), ta sử dụng circular statistics:

- **Circular mean**: $\mu_H = \text{atan2}\left(\frac{1}{N}\sum\sin(H_j), \frac{1}{N}\sum\cos(H_j)\right)$
- **Circular standard deviation**: $\sigma_H = \sqrt{-2\ln(R)}$ với $R$ là độ dài vector tổng
  - $R \approx 1$ → các màu tập trung tại một hướng (ít đa dạng)
  - $R \approx 0$ → màu phân bố tản mác khắp vòng tròn

**Lý do chọn**:
- Tính tinh gọn: Chỉ 9 chiều (3 moments × 3 kênh)
- Bất biến với phép tịnh tiến, xoay, scaling
- Skewness phân biệt tốt lông vằn/đốm vs màu đồng nhất
- Tốc độ truy vấn nhanh trong CSDL

#### 5.4.1.2 HSV Color Histogram

**Khái niệm**: Histogram màu mô tả phân bố tần suất giá trị màu trong ảnh. Hệ thống sử dụng không gian HSV với cấu hình:

| **Kênh** | **Số bin** | **Miền giá trị** | **Lý do** |
|---|---|---|---|
| Hue (H) | 12 | [0, 180] | Chia vòng tròn màu thành 12 vùng sắc thái chính |
| Saturation (S) | 4 | [0, 256] | Độ bão hòa đóng vai trò bổ trợ cho sắc thái |
| Value (V) | 4 | [0, 256] | Tăng bất biến với thay đổi ánh sáng môi trường |
| **Tổng** | **192** | | |

**Chuẩn hóa L1-Normalization**:

$$h'_i = \frac{h_i}{\sum_{j=1}^{192} h_j}$$

Sau chuẩn hóa, tổng giá trị vector = 1, trở thành hàm mật độ xác suất.

**Độ đo khoảng cách - Chi-Squared Distance**:

$$d_{\chi^2}(q, p) = \sum_{i=1}^{192} \frac{(q_i - p_i)^2}{q_i + p_i + \epsilon}$$

Chi-Squared phạt mạnh sự khác biệt ở bins tần suất cao (màu chủ đạo), ít phạt bins thưa.

**Lý do chọn**:
- Phân biệt màu sắc hiệu quả: Tiger (cam-đen) vs Giraffe (vàng-nâu) rõ rệt
- Bất biến với biến đổi hình học (tịnh tiến, xoay, tỷ lệ)
- Kết hợp tốt với Color Moments: histogram cho phổ toàn cục, moments cho phân bố chi tiết
- Cấu hình 12×4×4 dung hòa độ phân giải vs tránh overfitting

**Giá trị thông tin**:
- Phân biệt tốt: Blue jay (xanh lam) vs Tiger (cam) vs Panda (đen trắng)
- Phân biệt kém: Các loài màu nâu/xám (Bear, Elephant) - cần bổ sung texture/shape features

### 5.4.2 Đặc trưng hình dạng {#đặc-trưng-hình-dạng}

Hệ thống sử dụng hai đặc trưng hình dạng: Hu Moments và HOG (Histogram of Oriented Gradients).

#### 5.4.2.1 Hu Moments

**Khái niệm**: Hu Moments là tập hợp 7 chỉ số bất biến được tính từ moment của hình ảnh, có tính bất biến với tịnh tiến, quay, và tỷ lệ (scale).

**5 giai đoạn tính toán**:

**Giai đoạn 1 - Moment cơ bản (Raw Moments)**:

$$M_{pq} = \sum_{x,y} x^p y^q I(x,y)$$

trong đó $I(x,y)$ là giá trị pixel tại $(x,y)$. Đặc biệt $M_{00}$ là diện tích vật thể (tổng pixel trắng).

**Giai đoạn 2 - Moment trung tâm (Central Moments) - Bất biến tịnh tiến**:

$$\mu_{pq} = \sum_{x,y} (x-\bar{x})^p (y-\bar{y})^q I(x,y)$$

trong đó $(\bar{x}, \bar{y}) = \frac{M_{10}}{M_{00}}, \frac{M_{01}}{M_{00}}$ là trọng tâm. Phép trừ triệt tiêu vị trí tuyệt đối.

**Giai đoạn 3 - Moment chuẩn hóa (Normalized Central Moments) - Bất biến tỷ lệ**:

$$\hat{\mu}_{pq} = \frac{\mu_{pq}}{\mu_{00}^{(p+q)/2+1}}$$

Triệt tiêu yếu tố kích thước. Voi đứng xa (nhỏ) hay gần (to) cho cùng giá trị.

**Giai đoạn 4 - 7 chỉ số Hu Moments (bất biến phép xoay)**:

- $h_1 = \hat{\mu}_{20} + \hat{\mu}_{02}$ → Phân bố khối lượng tổng thể
- $h_2 = (\hat{\mu}_{20} - \hat{\mu}_{02})^2 + 4\hat{\mu}_{11}^2$ → Sự bất đối xứng theo trục
- $h_3 = (\hat{\mu}_{30} - 3\hat{\mu}_{12})^2 + (3\hat{\mu}_{21} - \hat{\mu}_{03})^2$ → Đặc điểm góc cạnh
- $h_4 = (\hat{\mu}_{30} + \hat{\mu}_{12})^2 + (\hat{\mu}_{21} + \hat{\mu}_{03})^2$ → Phân tán theo đường chéo
- $h_5, h_6, h_7$ → Các chỉ số phân biệt gương ảnh và bất đối xứng phức tạp

**Giai đoạn 5 - Log Transform**:

$$h'_i = \log(|h_i| + 1)$$

Đưa giá trị rất nhỏ về dải số thực dễ quản lý, ổn định tính toán khoảng cách.

**Lý do chọn**:
- Bất biến với tịnh tiến, quay, tỷ lệ (scale invariant) - rất quan trọng
- Mô tả hình dạng tổng thể (silhouette) độc lập với màu/texture
- Chỉ 7 chiều, dễ tích hợp
- Voi (thân to), Hươu cao cổ (cổ dài), Kangaroo (hai chân) dễ phân biệt

**Giá trị thông tin**:
- Phân biệt rất tốt: Voi vs Hươu cao cổ vs Kangaroo (hình dạng cơ bản khác)
- Phân biệt khá: Tiger vs Leopard (cùng hình dáng mèo, cần bổ sung texture)

#### 5.4.2.2 HOG (Histogram of Oriented Gradients)

**Khái niệm**: HOG mô tả phân bố hướng của gradient (đạo hàm) trong ảnh. Gradient phản ánh cạnh và biên, là thông tin cấu trúc quan trọng.

**Bước 1 - Tính Gradient**:

Với mỗi pixel trong ảnh xám, tính gradient theo trục $x$ và $y$:

$$G_x = \text{Sobel}(\text{image}, \text{kernel_x})$$
$$G_y = \text{Sobel}(\text{image}, \text{kernel_y})$$

Tính độ lớn và hướng:

$$\text{magnitude} = \sqrt{G_x^2 + G_y^2}$$
$$\text{orientation} = \arctan2(G_y, G_x) \in [0, 180°]$$

**Bước 2 - Chia Cell và tính Histogram**:

Chia ảnh 224×224 → 224÷8 = 28 (resize để chia hết) → 28×28 pixels = 196 cells (mỗi cell 8×8)

Mỗi cell tạo histogram 9 bins (mỗi bin = 20°). Mỗi pixel đóng góp độ lớn vào bin tương ứng với hướng.

Tổng số đặc trưng: 196 cells × 9 bins = 1764 chiều (trước PCA).

**Bước 3 - Block Normalization**:

Nhóm 2×2 cells thành 1 block. Với normalization:

1. L2-norm: $v' = v / \sqrt{\|v\|^2 + \epsilon^2}$
2. Clipping: Giới hạn $v'_i \leq 0.2$
3. Renormalize lại

Loại bỏ ảnh hưởng của sự thay đổi độ sáng local.

**Bước 4 - Giảm chiều PCA**:

Vector HOG ban đầu 1764 chiều → PCA giảm xuống 64 chiều, giữ ~95% phương sai.

Giảm dư thừa dữ liệu, tránh overfitting.

**Lý do chọn**:
- Mô tả cấu trúc hình dạng và bố cục cơ thể: gradient phản ánh đường biên và cạnh
- Bổ sung thông tin chi tiết mà Hu Moments (chỉ 7 chiều) không thể hiện
- Bất biến một phần với thay đổi độ sáng (nhờ block normalization)
- Kết hợp mạnh với color features: HOG tập trung hình dạng, Color focus màu sắc, LBP focus texture

**Giá trị thông tin**:
- Giraffe: Cổ dài → gradient dọc theo cổ, tạo signature riêng
- Elephant: Vòi dài cong → gradient cong đặc biệt
- Kangaroo: Hai chân → hình tam giác gradient mạnh ở chân/đuôi
- Rất hữu ích để phân biệt chim (cánh, đuôi) vs thú bốn chân

### 5.4.3 Đặc trưng kết cấu: Uniform LBP {#đặc-trưng-kết-cấu-lbp-histogram}

**Khái niệm**: Local Binary Pattern (LBP) mô tả texture cục bộ bằng cách so sánh pixel trung tâm với các pixel lân cận (8 pixel trong hình vuông 3×3).

**Công thức LBP cơ bản**:

$$\text{LBP}(x_c, y_c) = \sum_{n=0}^{7} s(g_n - g_c) \cdot 2^n$$

trong đó:
- $g_c$: giá trị pixel trung tâm
- $g_n$: giá trị 8 pixel lân cận
- $s(x) = 1$ nếu $x \geq 0$, else $s(x) = 0$ → mã nhị phân 8-bit

**Ví dụ**:

$$\begin{matrix} 2 & 4 & 7 \\ 5 & 3 & 6 \\ 2 & 1 & 8 \end{matrix}$$

So sánh pixel trung tâm (3) với lân cận: [0, 1, 1, 1, 1, 1, 1, 0] (theo thứ tự 0°, 45°, ..., 315°)

→ LBP = 01111110 (binary) = 126 (decimal)

**Uniform LBP (Cải tiến)**:

LBP truyền thống cần 256 bins. Ojala tìm thấy ~90% ảnh tự nhiên rơi vào uniform patterns (≤ 2 lần thay đổi bit trong chuỗi vòng).

**Mẫu đồng nhất**: Ví dụ
- Đồng nhất: 00011100 (2 lần chuyển 0→1 và 1→0)
- Không đồng nhất: 01010100 (6 lần chuyển)

**Uniform LBP 56D**:
- 58 mẫu uniform khác nhau
- Loại bỏ 2 mẫu cực đoan (00000000, 11111111) vì không mang info phân biệt
- Còn 56 patterns → vector 56 chiều

**Chuẩn hóa L1-Normalization**:

$$h'_i = \frac{h_i}{\sum_j h_j}$$

Chuyển histogram thành phân bố xác suất.

**Lý do chọn**:
- Giảm chiều (256D → 56D) tránh overfitting
- Capture kết cấu bề mặt lông/da động vật
- Tiger, Leopard: sọc/đốm → ULBP histogram peak ở edges/corners
- Porcupine: gai nhọn → ULBP peak ở điểm/chấm
- Bất biến với thay đổi độ sáng (chỉ so sánh tương đối)

**Giá trị thông tin**:
- Rất cao cho Tiger, Leopard (sọc/đốm rõ)
- Cao cho Porcupine, Giraffe (họa tiết)
- Thấp cho các loài lông trơn đồng nhất

### 5.4.4 Chuẩn hóa các giá trị đặc trưng {#chuẩn-hóa-các-giá-trị-đặc-trưng}

Sau khi trích xuất, các vector đặc trưng có phạm vi giá trị khác nhau. Chuẩn hóa giúp:
- Các đặc trưng có cùng thang đo khi tính khoảng cách
- Tránh đặc trưng có giá trị lớn dominate các giá trị nhỏ

**L1-Normalization** (cho Histogram):

$$h'_i = \frac{h_i}{\sum_j h_j}$$

Dùng cho HSV Histogram, Uniform LBP → chuyển thành phân bố xác suất.

**Robust Scaler** (cho Color Moments, HOG):

$$x' = \frac{x - Q_2}{Q_3 - Q_1}$$

trong đó $Q_1, Q_2, Q_3$ là tứ phân vị thứ 1, 2 (median), 3.

Khác với z-score normalization, Robust Scaler bỏ qua outliers, chỉ dựa vào 50% dữ liệu giữa → ổn định hơn.

**Log Transform** (cho Hu Moments):

$$h'_i = \log(|h_i| + 1)$$

Đưa giá trị rất nhỏ về dải dễ quản lý (e.g., [1.0, 20.0]).

### 5.4.5 Vector đặc trưng tổng hợp {#vector-đặc-trưng-tổng-hợp}

Các vector thành phần được nối lại thành vector tổng hợp:

$$V = [V_{CM}, V_{HSV}, V_{ULBP}, V_{Hu}, V_{HOG}]$$

trong đó:
- $V_{CM}$ = 9 chiều (Color Moments sau RobustScaler)
- $V_{HSV}$ = 128 chiều (HSV Histogram sau L1-norm)
- $V_{ULBP}$ = 56 chiều (Uniform LBP sau L1-norm)
- $V_{Hu}$ = 7 chiều (Hu Moments sau Log transform)
- $V_{HOG}$ = 64 chiều (HOG sau PCA + RobustScaler)

**Tổng: 9 + 128 + 56 + 7 + 64 = 264 chiều**

Vector 264 chiều này lưu trữ trong cơ sở dữ liệu PostgreSQL + pgvector, sẵn sàng cho giai đoạn truy vấn.

## 5.5. So khớp đặc trưng và tính độ tương đồng {#so-khớp-đặc-trưng-và-tính-độ-tương-đồng}

## 5.6. Xếp hạng kết quả tìm kiếm {#xếp-hạng-kết-quả-tìm-kiếm}

Sau khi tính khoảng cách giữa ảnh truy vấn và toàn bộ ảnh trong cơ sở dữ liệu, hệ thống thực hiện xếp hạng kết quả.

Danh sách kết quả được sắp xếp:

Tăng dần theo khoảng cách, hoặc

Giảm dần theo độ tương đồng.

Sau đó hệ thống chọn ra ***￼*K ảnh đứng đầu** để hiển thị cho người dùng.

Các giá trị thường sử dụng:

Top-5

Top-10

Việc chỉ hiển thị một số lượng ảnh giới hạn giúp người dùng dễ quan sát và đánh giá kết quả hơn.

## 5.7. Kết quả trung gian của hệ thống {#kết-quả-trung-gian-của-hệ-thống}

Trong quá trình phát triển và kiểm thử, hệ thống lưu lại các kết quả trung gian để đánh giá tính đúng đắn của pipeline.

5.7.1 Ảnh sau phát hiện đối tượng

Ảnh có hiển thị bounding box từ YOLO, dùng để kiểm tra độ chính xác của bước phát hiện.

5.7.2 Ảnh sau xóa nền

Ảnh foreground sau khi xử lý bằng rembg, giúp đánh giá khả năng loại bỏ nhiễu.

5.7.2 Ảnh biểu diễn đặc trưng

Một số dạng biểu diễn trung gian như:

Histogram màu

Ảnh LBP

Bản đồ gradient của HOG

Các kết quả này giúp kiểm chứng rằng đặc trưng đã được trích xuất đúng như mong đợi.

## 5.8. Giao diện hệ thống {#giao-diện-hệ-thống}

# CHƯƠNG 6: DEMO VÀ ĐÁNH GIÁ HỆ THỐNG

## 6.1. Kết quả demo {#kết-quả-demo}

## 6.2. Đánh giá độ chính xác {#đánh-giá-độ-chính-xác}

## 6.3. Đánh giá tốc độ xử lý ảnh đầu vào và tìm kiếm {#đánh-giá-tốc-độ-xử-lý-ảnh-đầu-vào-và-tìm-kiếm}

## 6.4. Hạn chế của hệ thống {#hạn-chế-của-hệ-thống}

## 6.5. Hướng phát triển {#hướng-phát-triển}

# KẾT LUẬN

# 

# TÀI LIỆU THAM KHẢO

# 

# PHỤ LỤC
