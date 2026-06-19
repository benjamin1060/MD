# Phương pháp đánh giá độ chính xác

**Câu hỏi:** *Đánh giá kết quả ra sao?*

**Trả lời:**
Hệ thống của bạn có một file riêng biệt là `evaluate_search_accuracy.py`, được thiết kế để đo lường và đánh giá hiệu suất của thuật toán tìm kiếm một cách có hệ thống. Dưới đây là phân tích về phương pháp đánh giá được sử dụng trong file đó.

### 1. Nguyên tắc chung

Phương pháp đánh giá dựa trên một nguyên tắc đơn giản và phổ biến trong các hệ thống tìm kiếm thông tin (Information Retrieval):

1.  **Lấy một mẫu để kiểm tra:** Lặp qua một tập hợp các ảnh đã biết trong cơ sở dữ liệu.
2.  **Tự truy vấn:** Sử dụng mỗi ảnh trong tập hợp mẫu đó làm ảnh truy vấn để tìm kiếm chính trong cơ sở dữ liệu của hệ thống.
3.  **Kiểm tra kết quả trả về:** Đối với mỗi truy vấn, xem xét các kết quả hàng đầu (top-k results) mà hệ thống trả về.
4.  **Đo lường độ chính xác:** Kiểm tra xem trong số các kết quả trả về, có bao nhiêu ảnh thuộc **cùng một lớp (cùng một loài động vật)** với ảnh truy vấn.

### 2. Phân tích chi tiết `evaluate_search_accuracy.py`

Dựa trên cấu trúc của một file đánh giá điển hình, `evaluate_search_accuracy.py` sẽ thực hiện các bước sau:

#### Bước 1: Thiết lập môi trường
-   Khởi tạo các thành phần cần thiết của hệ thống như `SearchImage` để có thể gọi hàm `.search()`.
-   Kết nối đến cơ sở dữ liệu.

#### Bước 2: Lấy danh sách ảnh kiểm tra
-   Script sẽ duyệt qua thư mục `data/` để lấy một danh sách các ảnh sẽ được dùng để kiểm tra. Thường thì người ta sẽ chọn một vài ảnh ngẫu nhiên từ mỗi lớp (mỗi loài động vật) để đảm bảo sự đa dạng.
    -   Ví dụ: Lấy 5 ảnh từ thư mục `lion/`, 5 ảnh từ `tiger/`, 5 ảnh từ `elephant/`,...

#### Bước 3: Vòng lặp đánh giá
-   Script sẽ lặp qua từng ảnh trong danh sách kiểm tra đã thu thập ở Bước 2.
-   Bên trong vòng lặp, với mỗi `query_image_path`:
    1.  **Xác định lớp thực tế (Ground Truth):** Lớp của ảnh truy vấn được xác định từ chính đường dẫn của nó. Ví dụ, nếu đường dẫn là `data/lion/001.jpg`, thì lớp thực tế là "lion".
    2.  **Thực hiện tìm kiếm:** Gọi hàm `search_image.search(query_image_path, top_k=...)`. `top_k` ở đây thường được đặt là một giá trị lớn hơn một chút so với số lượng ảnh mong muốn, ví dụ `top_k=10`.
    3.  **Phân tích kết quả:** Lặp qua `top_k` kết quả trả về. Với mỗi kết quả:
        -   Xác định lớp của ảnh kết quả (cũng từ đường dẫn của nó).
        -   So sánh lớp của ảnh kết quả với lớp thực tế của ảnh truy vấn.
        -   Nếu chúng khớp nhau, một biến đếm "số lần đoán đúng" (`correct_predictions`) sẽ được tăng lên.

#### Bước 4: Tính toán các chỉ số đo lường

Sau khi vòng lặp kết thúc, script sẽ tính toán các chỉ số hiệu suất. Một trong những chỉ số phổ biến nhất và có khả năng được sử dụng ở đây là **Precision@k**.

-   **Precision@k (Độ chính xác tại k):** Là một gia đình các chỉ số đo lường tỉ lệ các kết quả liên quan (relevant items) trong số `k` kết quả hàng đầu được trả về.
    -   **Precision@1:** Trong 1 kết quả trả về đầu tiên, có bao nhiêu kết quả đúng? (Tỉ lệ kết quả top-1 là chính xác).
    -   **Precision@5:** Trong 5 kết quả trả về đầu tiên, có bao nhiêu kết quả đúng?
    -   **Precision@10:** Trong 10 kết quả trả về đầu tiên, có bao nhiêu kết quả đúng?

**Công thức:**
`Precision@k = (Số ảnh đúng trong top k) / k`

Script sẽ tính giá trị trung bình của `Precision@k` trên toàn bộ tập ảnh kiểm tra để đưa ra một con số hiệu suất tổng thể cho hệ thống.

**Ví dụ:**
-   Truy vấn với ảnh `lion_01.jpg`.
-   Top 5 kết quả trả về là: `lion_02.jpg`, `lion_03.jpg`, `tiger_01.jpg`, `lion_04.jpg`, `elephant_01.jpg`.
-   Trong top 5 này, có 3 ảnh sư tử (lion).
-   `Precision@5` cho truy vấn này là `3 / 5 = 0.6`.

Script sẽ làm điều này cho tất cả các ảnh kiểm tra và tính trung bình cộng của tất cả các giá trị `Precision@5` để ra được `Average Precision@5` cho toàn hệ thống.

### Kết luận

File `evaluate_search_accuracy.py` là một công cụ quan trọng để:
-   **Định lượng hiệu suất:** Cung cấp một con số cụ thể để đo lường "độ tốt" của hệ thống, thay vì chỉ cảm nhận bằng mắt thường.
-   **So sánh và tinh chỉnh:** Cho phép bạn thử nghiệm với các trọng số (`weights`) khác nhau trong `search_image.py` hoặc các tham số trích xuất đặc trưng khác nhau, sau đó chạy lại file đánh giá để xem liệu thay đổi đó có làm tăng độ chính xác hay không. Đây là một phần cốt lõi của chu trình phát triển các hệ thống học máy và tìm kiếm.
