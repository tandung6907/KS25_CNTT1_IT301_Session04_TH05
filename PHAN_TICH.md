# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Số dư | Không nhập; dùng lịch sử giao dịch | Số dư và cách tính; lịch sử ≤500 còn in khoản chi lớn nhất. Mẫu: `411.000đ`, `ZP003 120.000đ` | Không có khoản CHI: `Khoản chi lớn nhất: Không có` |
| 2. Nạp/chi | Loại (chuỗi), số tiền (chuỗi số nguyên) | Thêm mã tiếp theo, in số dư mới | Sai loại: `Loại phải là NAP hoặc CHI`; số tiền ≤0/không nguyên: `Số tiền phải là số nguyên dương`; chi vượt số dư: `Số dư không đủ: còn <tiền>`. Chi bằng số dư được phép |
| 3. Lịch sử dài | Không nhập | Nạp bộ mẫu 6 giao dịch và 20.000 giao dịch giả lập (20.006 giao dịch) | — |
| 4. Đo hiệu năng | Không nhập | Thời gian đệ quy/vòng lặp với n=200, 400, 800; kết quả thử n=5.000 | Đệ quy quá sâu: `gặp RecursionError` |
| 5. Thoát | Chọn `5` | `Đã đăng xuất ví. Tạm biệt!` | Lựa chọn khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Khởi tạo 6 giao dịch → lặp menu đến khi chọn 5. Chọn 1 thì tính số dư (≤500 dùng đệ quy, còn lại dùng vòng lặp); chọn 2 thì kiểm tra dữ liệu, số dư rồi mới ghi giao dịch; chọn 3 nạp lịch sử mẫu dài; chọn 4 đo thời gian và thử đệ quy sâu. Dữ liệu sai báo lỗi và quay lại menu.

## 3. Call stack của net_rec

Với 3 giao dịch, lời gọi đi xuống và trả kết quả như sau:

```text
net_rec(txs, 0)
  net_rec(txs, 1)
    net_rec(txs, 2)
      net_rec(txs, 3) -> 0  # điều kiện dừng
    <- kết quả giao dịch 2
  <- kết quả giao dịch 1
<- kết quả giao dịch 0
```

Với n giao dịch có tối đa n+1 khung (tính cả khung điều kiện dừng); bộ nhớ phụ O(n).

`sys.getrecursionlimit()` trên máy đo: **1000**. Vì vậy 5.000 giao dịch vượt giới hạn và gây `RecursionError`.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: **3.14.6**.

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.027 | 0.010 |
| 400 | 0.060 | 0.019 |
| 800 | 0.151 | 0.042 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | Tăng theo n, chậm hơn trong số đo | Tăng theo n, nhanh hơn trong số đo |
| Bộ nhớ phụ | O(n), do các khung lời gọi | O(1) |
| An toàn với lịch sử dài | Không; có thể `RecursionError` | Có; không phụ thuộc độ sâu đệ quy |

Không tăng giới hạn đệ quy vì giới hạn cao hơn không loại bỏ nguy cơ tràn stack và tốn tài nguyên; lịch sử có thể còn dài hơn. Vòng lặp xử lý lịch sử dài an toàn hơn.
