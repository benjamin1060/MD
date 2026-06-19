# Quy trình tìm kiếm, so sánh và kịch bản Demo

Phần này sẽ giải thích chi tiết cách hệ thống thực hiện tìm kiếm, vai trò của các trọng số (weights), và cung cấp một kịch bản để bạn có thể demo và giải thích cho giảng viên.

### 1. Quy trình tìm kiếm và so sánh

**Câu hỏi:** *Quá trình tìm kiếm, so sánh được diễn ra như thế nào(nhân hệ số nào?, ở đâu ra?, tuỳ chỉnh trên cơ sở nào?) những hệ số weight được thể hiện ra sao? Cụ thể chi tiết thì các vector được so sánh với nhau ra sao?*

**Phân tích mã nguồn (`src/engine/search_image.py` và `src/database/pgvector_repo.py`):**

Quá trình tìm kiếm không đơn giản là tìm kiếm trên một vector duy nhất, mà là một **phép tìm kiếm có trọng số trên nhiều loại đặc trưng khác nhau**.

#### Bước 1: Trích xuất đặc trưng cho ảnh truy vấn

Khi người dùng tải lên một ảnh để tìm kiếm, ảnh này sẽ đi qua cùng một quy trình như khi `insert_data.py` được chạy:
1.  Ảnh được chuẩn hóa (xóa nền, resize, chuyển sang HSV) bởi `StandardImage`.
2.  Các vector đặc trưng (color histogram, HOG, LBP, v.v.) được trích xuất bởi `FeatureExtractor`.

#### Bước 2: Truy vấn có trọng số trong PostgreSQL

Đây là phần cốt lõi của logic tìm kiếm, được thực hiện trong hàm `vector_similarity_search` của lớp `PgvectorRepository`.

-   **Đầu vào:** Hàm này nhận vào các vector đặc trưng của ảnh truy vấn và một dictionary chứa các **trọng số (weights)**.
-   **Các trọng số (Weights):**
    -   **Ở đâu ra?** Các trọng số này được định nghĩa sẵn trong `src/engine/search_image.py`:
      ```python
      # trong SearchImage.search()
      weights = {
          "color_histogram": 0.2,
          "spatial_color_histogram": 0.2,
          "color_moments": 0.1,
          "hog": 0.2,
          "hu_moments": 0.1,
          "lbp": 0.2
      }
      ```
    -   **Tùy chỉnh trên cơ sở nào?** Các trọng số này được thiết lập dựa trên **sự đánh giá chủ quan hoặc thực nghiệm** về tầm quan trọng của mỗi loại đặc trưng. Ví dụ:
        -   `color_histogram`, `spatial_color_histogram`, `hog`, `lbp` được gán trọng số cao (0.2), cho thấy rằng màu sắc, sự phân bố màu sắc, hình dạng cạnh và cấu trúc bề mặt được xem là quan trọng nhất.
        -   `color_moments` và `hu_moments` có trọng số thấp hơn (0.1), có thể vì chúng cung cấp thông tin tổng quát hơn và ít chi tiết hơn.
    -   **Ý nghĩa:** Tổng các trọng số bằng 1.0. Chúng quyết định "mức độ đóng góp" của điểm tương đồng từ mỗi loại đặc trưng vào điểm tương đồng cuối cùng.

#### Bước 3: Tính toán điểm tương đồng (Similarity Score)

Hàm `vector_similarity_search` xây dựng một câu lệnh SQL phức tạp để yêu cầu `pgvector` thực hiện việc tính toán.

-   **Phép đo khoảng cách:** Hệ thống sử dụng khoảng cách **L2 (Euclidean distance)**, được biểu diễn bằng toán tử `<->` trong `pgvector`. Khoảng cách L2 càng nhỏ, hai vector càng giống nhau.
-   **Công thức tính điểm tổng hợp:** Câu lệnh SQL về cơ bản sẽ tính một `total_distance` cho mỗi ảnh trong cơ sở dữ liệu theo công thức:

    ```sql
    -- Đây là phiên bản SQL được đơn giản hóa để minh họa
    SELECT
        image_path,
        (
            (features.color_histogram <-> query_color_histogram_vector) * weight_color_histogram +
            (features.spatial_color_histogram <-> query_spatial_color_histogram_vector) * weight_spatial_color_histogram +
            (features.color_moments <-> query_color_moments_vector) * weight_color_moments +
            (features.hog <-> query_hog_vector) * weight_hog +
            (features.hu_moments <-> query_hu_moments_vector) * weight_hu_moments +
            (features.lbp <-> query_lbp_vector) * weight_lbp
        ) AS total_distance
    FROM
        features
    ORDER BY
        total_distance ASC
    LIMIT 5;
    ```

    -   Với mỗi ảnh trong DB, nó tính khoảng cách L2 giữa vector của ảnh đó và vector của ảnh truy vấn cho **từng loại đặc trưng**.
    -   Mỗi khoảng cách sau đó được **nhân với trọng số tương ứng**.
    -   Tất cả các kết quả được **cộng lại** để tạo thành một điểm khoảng cách tổng hợp (`total_distance`).

#### Bước 4: Sắp xếp và trả về kết quả

-   Câu lệnh SQL sẽ sắp xếp tất cả các ảnh trong cơ sở dữ liệu dựa trên `total_distance` theo thứ tự **tăng dần** (khoảng cách càng nhỏ càng tốt).
-   Cuối cùng, nó trả về top 5 (hoặc một số lượng kết quả xác định) những ảnh có khoảng cách tổng hợp nhỏ nhất.

### 2. Kịch bản Demo và Giải thích

Đây là một kịch bản gợi ý để bạn trình bày cho giảng viên.

---

**Bắt đầu Demo**

**(Slide 1: Sơ đồ kiến trúc tìm kiếm)**

"Chào thầy, sau đây em xin trình bày về luồng hoạt động của chức năng tìm kiếm trong hệ thống của nhóm em."

"Khi người dùng tải một ảnh lên, ví dụ như ảnh con hổ này, hệ thống không trực tiếp so sánh ảnh. Thay vào đó, nó thực hiện 2 bước chính:"
1.  **Vector hóa ảnh truy vấn:** Ảnh con hổ được đưa qua một 'pipeline' trích xuất đặc trưng, giống hệt như khi chúng em xử lý dữ liệu ban đầu. Kết quả là chúng ta có một bộ 6 vector đặc trưng riêng biệt cho ảnh con hổ này, mỗi vector đại diện cho một khía cạnh: biểu đồ màu, mô-men màu, HOG, Hu, LBP, và biểu đồ màu không gian.
2.  **Truy vấn tương đồng có trọng số:** Hệ thống sẽ gửi bộ 6 vector này xuống cơ sở dữ liệu PostgreSQL, nơi đã được cài đặt extension `pgvector` để thực hiện tìm kiếm tương đồng hiệu năng cao.

**(Mở file `src/engine/search_image.py` - trỏ vào dictionary `weights`)**

"Đây là phần quan trọng nhất của logic tìm kiếm. Hệ thống của chúng em không coi tất cả 6 đặc trưng là quan trọng như nhau. Thay vào đó, chúng em định nghĩa một bộ **trọng số (weights)** cho từng loại đặc trưng."

"Ví dụ, ở đây thầy có thể thấy `color_histogram` và `hog` có trọng số là 0.2, trong khi `hu_moments` chỉ có trọng số 0.1. Điều này có nghĩa là khi tìm kiếm, hệ thống sẽ ưu tiên sự tương đồng về 'màu sắc' và 'hình dạng cạnh' hơn là sự tương đồng về 'hình dạng tổng thể' (Hu moments)."

"Các trọng số này được nhóm em xác định qua quá trình thực nghiệm để đạt được kết quả tìm kiếm tốt nhất với bộ dữ liệu hiện tại. Tổng các trọng số này luôn bằng 1."

**(Mở file `src/database/pgvector_repo.py` - trỏ vào hàm `vector_similarity_search`)**

"Dựa trên các vector truy vấn và bộ trọng số, hệ thống sẽ tự động xây dựng một câu lệnh SQL để `pgvector` thực thi. Câu lệnh này làm nhiệm vụ sau cho MỖI ảnh trong cơ sở dữ liệu:"

1.  **Tính khoảng cách L2 (Euclidean) cho từng cặp vector.** Ví dụ: tính khoảng cách giữa vector HOG của ảnh con hổ truy vấn và vector HOG của một ảnh con sư tử trong DB.
2.  **Nhân khoảng cách đó với trọng số tương ứng.** Ví dụ: `distance_HOG * 0.2`.
3.  **Cộng tất cả các kết quả đã nhân trọng số lại** để ra một con số duy nhất gọi là 'Điểm khác biệt tổng hợp' (Total Distance).

"Về bản chất, công thức tính điểm khác biệt sẽ là:"

`(dist_color * 0.2) + (dist_spatial * 0.2) + (dist_colormoments * 0.1) + (dist_hog * 0.2) + (dist_hu * 0.1) + (dist_lbp * 0.2)`

"Cuối cùng, câu lệnh SQL sẽ sắp xếp toàn bộ cơ sở dữ liệu dựa trên 'Điểm khác biệt tổng hợp' này theo thứ tự từ thấp đến cao, và trả về 5 ảnh có điểm thấp nhất, tức là 5 ảnh giống nhất."

**(Chạy thử ứng dụng, tìm kiếm một ảnh và hiển thị kết quả)**

"Và đây là kết quả. 5 ảnh này là 5 ảnh có 'Điểm khác biệt tổng hợp' thấp nhất so với ảnh con hổ mà chúng ta đã tải lên, dựa trên sự kết hợp có trọng số của cả 6 loại đặc trưng."

"Cách tiếp cận này giúp hệ thống rất linh hoạt. Nếu sau này chúng em nhận thấy đặc trưng HOG không hiệu quả, chúng em chỉ cần vào file cấu hình này, giảm trọng số của HOG xuống và tăng trọng số cho các đặc trưng khác, mà không cần thay đổi bất kỳ logic phức tạp nào khác."

---
