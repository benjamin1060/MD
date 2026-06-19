# Kiến trúc hệ thống và luồng dữ liệu

Phần này giải thích cách hệ thống lưu trữ dữ liệu, vai trò của script `insert_data.py`, và cấu trúc của các vector đặc trưng trong cơ sở dữ liệu.

### 1. Kiến trúc lưu trữ

**Câu hỏi:** *Ảnh hệ thống lưu ở local máy, thứ lưu ở postgresql server là vector feature của các ảnh, đúng không?*

**Trả lời:**
Đúng vậy. Kiến trúc của hệ thống được phân chia rõ ràng:
-   **Ảnh gốc:** Được lưu trữ trực tiếp trên hệ thống file cục bộ (local machine) trong thư mục `data/`.
-   **Vector đặc trưng (Feature Vectors):** Các vector này, sau khi được trích xuất từ mỗi ảnh, sẽ được lưu trữ trong cơ sở dữ liệu **PostgreSQL** với extension `pgvector`.

Cách tiếp cận này có ưu điểm:
-   **Tối ưu truy vấn:** `pgvector` cung cấp khả năng truy vấn và tìm kiếm sự tương đồng (similarity search) trên dữ liệu vector một cách hiệu quả và nhanh chóng, điều mà hệ thống file thông thường không làm được.
-   **Giảm tải cho ứng dụng:** Việc tính toán và lưu trữ trước các vector đặc trưng giúp ứng dụng tìm kiếm không phải thực hiện lại bước trích xuất đặc trưng cho toàn bộ cơ sở dữ liệu mỗi khi có yêu cầu mới, từ đó tăng tốc độ phản hồi.
-   **Quản lý tập trung:** Dữ liệu vector được quản lý tập trung trong một CSDL quan hệ, dễ dàng cho việc sao lưu, phục hồi và bảo trì.

### 2. Vai trò của `insert_data.py`

**Câu hỏi:** *File `insert_data.py` đó là để làm gì?*

**Trả lời:**
File `insert_data.py` đóng vai trò là một script **ETL (Extract, Transform, Load)** cho hệ thống. Chức năng chính của nó là chuẩn bị dữ liệu để đưa vào cơ sở dữ liệu vector, bao gồm các bước:

1.  **Extract (Trích xuất):** Đọc danh sách các file ảnh từ các thư mục trong `data/`.
2.  **Transform (Biến đổi):** Với mỗi ảnh, script thực hiện một chuỗi các thao tác:
    *   **Tiền xử lý ảnh:** Chuẩn hóa kích thước, tỉ lệ, và có thể cả việc tách nền (mặc dù ghi chú cho biết ảnh đã được tách nền sẵn).
    *   **Trích xuất đặc trưng:** Gọi các module trong `src/domain/` để tính toán ra các vector đặc trưng: Color Histogram, Spatial Color Histogram, Color Moments, HOG, Hu Moments, và LBP.
3.  **Load (Tải):**
    *   Kết nối đến cơ sở dữ liệu PostgreSQL.
    *   Thực hiện câu lệnh `INSERT` để lưu đường dẫn của ảnh (image path) cùng với các vector đặc trưng tương ứng vào bảng `features`.

Tóm lại, `insert_data.py` là công cụ để "dạy" cho hệ thống về bộ dữ liệu ảnh của bạn. Bạn chỉ cần chạy nó một lần (hoặc mỗi khi có dữ liệu ảnh mới) để xây dựng hoặc cập nhật cơ sở dữ liệu vector.

### 3. Cấu trúc Vector trong Cơ sở dữ liệu

**Câu hỏi:** *Sau khi `insert_data` xong thì có vector_db đúng chứ? Vector này được lưu riêng với mỗi ảnh, mỗi ảnh có 6 vector riêng hay gộp lại thành 1 vector chung?*

**Trả lời:**
Đúng, sau khi chạy `insert_data.py`, bạn sẽ có một cơ sở dữ liệu vector (chính xác hơn là một bảng chứa các vector).

Dựa trên phân tích mã nguồn, đặc biệt là file `src/database/pgvector_repo.py` và `insert_data.py`, các vector đặc trưng được **lưu riêng biệt cho mỗi ảnh trong các cột khác nhau** của cùng một hàng (record).

Cấu trúc bảng `features` trong PostgreSQL sẽ tương tự như sau:

| id (PK) | image_path (TEXT) | color_histogram (VECTOR) | spatial_color_histogram (VECTOR) | color_moments (VECTOR) | hog (VECTOR) | hu_moments (VECTOR) | lbp (VECTOR) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `data/lion/001.jpg` | `[0.1, 0.5, ...]` | `[0.2, 0.3, ...]` | `[0.9, 0.1, ...]` | `[0.0, 0.8, ...]` | `[0.4, 0.6, ...]` | `[0.7, 0.2, ...]` |
| 2 | `data/tiger/001.jpg` | `[0.4, 0.2, ...]` | `[0.1, 0.8, ...]` | `[0.3, 0.5, ...]` | `[0.6, 0.1, ...]` | `[0.9, 0.2, ...]` | `[0.5, 0.4, ...]` |
| ... | ... | ... | ... | ... | ... | ... | ... |

**Lý do cho việc lưu riêng:**
-   **Linh hoạt trong tìm kiếm:** Việc lưu riêng từng vector cho phép hệ thống tìm kiếm áp dụng các "trọng số" (weights) khác nhau cho từng loại đặc trưng. Ví dụ, bạn có thể cho rằng "màu sắc" (color histogram) quan trọng hơn "hình dạng" (hu moments) và điều chỉnh thuật toán tìm kiếm cho phù hợp.
-   **Phân tích và gỡ lỗi:** Dễ dàng hơn để kiểm tra và phân tích giá trị của từng loại đặc trưng một cách độc lập.
-   **Mở rộng:** Dễ dàng thêm một loại đặc trưng mới trong tương lai bằng cách thêm một cột vector mới mà không ảnh hưởng đến các đặc trưng hiện có.

Việc gộp tất cả thành một vector chung (concatenation) cũng là một phương pháp, nhưng nó làm mất đi sự linh hoạt kể trên. Hệ thống của bạn đã chọn một thiết kế tốt hơn bằng cách giữ chúng riêng biệt.
