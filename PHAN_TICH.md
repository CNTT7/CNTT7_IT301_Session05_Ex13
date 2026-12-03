# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `busiest_window_v1(trips, k)` | `trips`: danh sách số chuyến theo giờ; `k`: số nguyên, độ dài khung. | `(giờ_bắt_đầu, tổng_số_chuyến)` của khung lớn nhất. Khung bằng nhau lấy giờ bắt đầu sớm hơn. | `k <= 0`, `k > len(trips)`, hoặc danh sách rỗng: `None`. |
| `busiest_window_v2(trips, k)` | Cùng kiểu đầu vào với `v1`. | Cùng bộ kết quả với `v1`. | Cùng các trường hợp trả `None` với `v1`. |
| `window_message(trips, k)` | Cùng kiểu dữ liệu `trips` và `k`. | Một chuỗi thông báo cao điểm, ví dụ: `"Cao điểm 3 giờ: từ giờ thứ 16 đến giờ thứ 18, 171 chuyến."` | `k <= 0`: thông báo độ dài khung. `k > len(trips)` hoặc rỗng: `"Chưa đủ dữ liệu: cần ít nhất k giờ."` |

Các hàm không thay đổi `trips`. Khi `k == len(trips)`, khung duy nhất bắt đầu ở giờ 0. Với tổng bằng nhau, chỉ thay kết quả khi tổng lớn hơn để luôn giữ khung bắt đầu sớm nhất.

## 2. Giải pháp 1

Ý tưởng:

Giải pháp vét cạn duyệt từng giờ bắt đầu có thể tạo khung dài k, cộng riêng k phần tử của khung đó rồi so sánh tổng. Vì không ghi lại dữ liệu trung gian, thêm một khung cần cộng lại toàn bộ k phần tử.

Dữ liệu ví dụ có k = 3. Khung giờ 16–18 là 47 + 66 + 58 = 171; giải pháp kiểm tra các khung khác và giữ tổng lớn nhất. Nếu hai tổng bằng nhau, thuật toán không ghi đè khung cũ nên chọn khung sớm hơn.

Minh họa trên ví dụ ở mục 1:

Mã giả:

```text
nếu k <= 0 hoặc k > len(trips): trả về None
best_start = 0
best_total = không có
với start từ 0 đến len(trips) - k:
    current_total = 0
    với offset từ 0 đến k - 1:
        current_total = current_total + trips[start + offset]
    nếu best_total không có hoặc current_total > best_total:
        best_start = start
        best_total = current_total
trả về (best_start, best_total)
```

## 3. Giải pháp 2

Ý tưởng:

Giải pháp cửa sổ trượt cộng khung đầu tiên một lần, sau đó dịch khung sang phải bằng cách trừ phần tử rời khỏi khung trước và cộng phần tử mới. Mỗi bước chỉ xử lý hai phần tử, không cộng lại k phần tử.

Trên ví dụ k = 3, khung đầu giữ 12 + 8 + 5 rồi các khung tiếp theo được cập nhật bằng phép trừ/phép cộng. Khi khung 16–18 cho 171 và chưa có tổng nào lớn hơn, chương trình trả khung bắt đầu 16.

Minh họa trên ví dụ ở mục 1:

Mã giả:

```text
nếu k <= 0 hoặc k > len(trips): trả về None
current_total = 0
với offset từ 0 đến k - 1:
    current_total = current_total + trips[offset]
best_start = 0
best_total = current_total
với start từ 1 đến len(trips) - k:
    current_total = current_total - trips[start - 1]
    current_total = current_total + trips[start + k - 1]
    nếu current_total > best_total:
        best_start = start
        best_total = current_total
trả về (best_start, best_total)
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Phép cộng GP1 | Cập nhật GP2 |
|---|---:|---:|---:|---:|
| n = 20.000, k = 100 | 0.058341 | 0.001407 | 1.990.100 | 100 phép cộng ban đầu + 19.900 phép trừ + 19.900 phép cộng |
| n = 20.000, k = 1.000 | 0.601655 | 0.001419 | 19.001.000 | 1.000 phép cộng ban đầu + 19.000 phép trừ + 19.000 phép cộng |
| n = 40.000, k = 100 | 0.119856 | 0.002844 | 3.990.100 | 100 phép cộng ban đầu + 39.900 phép trừ + 39.900 phép cộng |
| n = 40.000, k = 1.000 | 1.408579 | 0.002841 | 39.001.000 | 1.000 phép cộng ban đầu + 39.000 phép trừ + 39.000 phép cộng |
| n = 80.000, k = 100 | 0.250921 | 0.005926 | 7.990.100 | 100 phép cộng ban đầu + 79.900 phép trừ + 79.900 phép cộng |
| n = 80.000, k = 1.000 | 2.605432 | 0.005634 | 79.001.000 | 1.000 phép cộng ban đầu + 79.000 phép trừ + 79.000 phép cộng |

Đo bằng `timeit.repeat(..., number=1, repeat=3)` và lấy thời gian nhỏ nhất. Phiên bản Python: Python 3.14.5. Máy đo: Windows 11 64-bit SP0, Intel64 Family 6 Model 154 (GenuineIntel). Dữ liệu ngẫu nhiên cố định bằng `random.Random(1)`.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n × k) | O(n) sau khung đầu O(k) |
| Bộ nhớ phụ (Big-O) | O(1) | O(1) |
| Kết quả đo | Chậm hơn rõ rệt; n = 80.000, k = 1.000 mất khoảng 2,605 giây | Cỡ 0,006 giây ở các n lớn |
| Dễ đọc, dễ bảo trì | Trực tiếp, dễ hiểu và dễ chứng minh | Cũng rõ ràng; cần chú ý công thức bỏ/thêm phần tử |
| Phù hợp với bối cảnh | Không phù hợp khi dữ liệu 20 năm và khung lớn | Phù hợp: chạy ổn định dưới 2 giây và thậm chí tối ưu khi k lớn |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (cửa sổ trượt)** cho `window_message`. Bảng đo cho thấy nó giảm số phép cộng cỡ n × k xuống cỡ n, vẫn giữ bộ nhớ O(1), cho kết quả giống nhau, và đáp ứng dữ liệu 175.200 giờ trong giới hạn 2 giây. Giải pháp 1 chỉ là giải pháp đối chứng dễ đọc.

## 6. Chạy tay

| Khung | Giải pháp 1: tổng, số phép cộng | Giải pháp 2: tổng, số phép cộng |
|---|---|---|
| `[3,1,4]` | 8, 3 phép cộng | 8; cộng khung đầu 3 số (tổng số cộng ban đầu) |
| `[1,4,1]` | 6, 3 phép cộng | 6; dịch khung, trừ 3, cộng 1 |
| `[4,1,5]` | 10, 3 phép cộng | 10; dịch khung, trừ 1, cộng 5 |
| `[1,5,9]` | 15, 3 phép cộng | 15; dịch khung, trừ 4, cộng 9 |

Tổng riêng của các khung là 8, 6, 10, 15. Giải pháp 1 thực hiện 4 × 3 = 12 phép cộng. Giải pháp 2 thực hiện 3 phép cộng để tạo khung đầu, sau đó thực hiện 3 phép trừ và 3 phép cộng để cập nhật ba khung còn lại. Theo nghĩa chỉ đếm phép cộng, giải pháp 2 làm 6 phép cộng; theo nghĩa tham chiếu được dịch/cập nhật, có 3 bước dịch và mỗi bước truy cập hai phần tử.
