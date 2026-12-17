# Phân tích và thiết kế: thẻ thành viên WinMart

## 1. Input / Output

Dữ liệu: `members` là dict `{số điện thoại đã chuẩn hóa (str): điểm (int)}`.
Mọi số điện thoại nhập vào đều đi qua `normalize_phone` (bỏ khoảng trắng, dấu chấm) rồi `check_phone` (10 chữ số, bắt đầu bằng 0).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra điểm | Số điện thoại (str) | `Thành viên 0912345678: 120 điểm` | Bẫy 1: `0912 345 678`, `0912.345.678` cho cùng kết quả. Bẫy 2: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Bẫy 4 / số lạ: `Lỗi: Không có thành viên <số>` |
| 2. Đăng ký | Số điện thoại (str) | `Đã đăng ký 0977888999, điểm: 0` | Bẫy 1: số đã có (viết kiểu nào cũng vậy) → `Lỗi: Số điện thoại đã là thành viên`. Bẫy 2: lỗi số sai dạng |
| 3. Tích điểm | Số điện thoại (str), số tiền (str → int) | `Cộng 125 điểm. Tổng: 125 điểm` (125.900 đ → 125 điểm) | Bẫy 2, 4: lỗi số điện thoại / không có thành viên. Bẫy 3: `999`, `-5000`, `12.5`, `abc`, rỗng → `Lỗi: Số tiền phải là số nguyên từ 1000 trở lên`, điểm không đổi |
| 4. Đổi điểm | Số điện thoại (str), số điểm (str → int) | `Đổi điểm thành công. Còn lại: 25 điểm` | Bẫy 3: `0`, `-1`, `x` → `Lỗi: Số điểm đổi phải là số nguyên dương`. Đổi quá → `Lỗi: Không đủ điểm (hiện có 125)`. Điểm không đổi. Bẫy 2, 4 như trên |
| 5. Hủy thẻ | Số điện thoại (str) | `Đã hủy thẻ 0901112223 (0 điểm bị hủy)` | Bẫy 4: hủy lại, hoặc tra / tích / đổi sau khi hủy → `Lỗi: Không có thành viên 0901112223` |
| 6. Thoát | (không) | `Đang có 4 thành viên. Tạm biệt!` | — |
| Menu sai | Lựa chọn khác 1–6 | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

```
members ← make_members()
lặp mãi:
    in menu; đọc lựa chọn
    nếu lựa chọn = 6: in "Đang có <len(members)> thành viên. Tạm biệt!"; dừng
    nếu lựa chọn ∉ {1..5}: in "Lựa chọn không hợp lệ..."; quay lại menu
    thử:
        đọc số điện thoại
        1: điểm ← find_member → in điểm
        2: số ← register → in "Đã đăng ký ..."
        3: find_member (kiểm tra số) → đọc số tiền → add_points → in điểm cộng, tổng
        4: find_member (kiểm tra số) → đọc số điểm → redeem → in điểm còn lại
        5: điểm ← cancel → in "Đã hủy thẻ ..."
    bắt ValueError e: in "Lỗi: " + e      (không dừng chương trình)
```

Bên trong mỗi hàm nghiệp vụ (không `input`/`print`, lỗi thì `raise ValueError`):

1. `phone ← check_phone(normalize_phone(text))`
2. `phone in members?` (tra dict) → không có thì báo `Không có thành viên <phone>` (riêng `register`: có rồi thì báo `đã là thành viên`).
3. Đổi số tiền / số điểm bằng `int(...)`; lỗi chuyển kiểu hoặc sai miền giá trị → `ValueError`.
4. Chỉ khi mọi kiểm tra qua hết mới ghi vào dict → lỗi không làm đổi điểm.

## 3. Dict hay list

| | List `[(số, điểm), ...]` | Dict `{số: điểm}` |
|---|---|---|
| Cách tra | Duyệt từng phần tử, so sánh số điện thoại | Băm khóa, nhảy thẳng tới ô chứa khóa |
| Big-O một lần tra | O(n) | O(1) trung bình |
| 100.000 lần tra, n = 200.000 | Xấu nhất 100.000 × 200.000 = **2 × 10¹⁰** phép so sánh; trung bình (tìm thấy ở giữa) ≈ **10¹⁰** | ≈ 100.000 lần băm + vài phép so sánh mỗi lần ≈ **10⁵** |

Python làm khoảng 10⁷–10⁸ phép so sánh mỗi giây, nên cách dùng list mất vài phút đến vài chục phút. Cách dùng dict xong trong khoảng 0,1 giây, đạt yêu cầu dưới 2 giây (Bẫy 5). Code không có vòng `for` duyệt thành viên: `find_member` và `register` chỉ dùng `phone in members`, `members[phone]`.

## 4. Chuẩn hóa số điện thoại

Dict so khóa **chính xác từng ký tự**: `"0912 345 678"`, `"0912.345.678"` và `"0912345678"` là ba khóa khác nhau, có mã băm khác nhau. Vì vậy phải đưa mọi cách viết về một dạng duy nhất **trước** khi tra hoặc thêm vào dict.

Nếu bỏ bước chuẩn hóa:

- Tra `0912 345 678` sẽ báo "Không có thành viên" dù khách có thẻ, nên khách không được tích hay đổi điểm.
- Đăng ký `0912 345 678` sẽ **tạo thẻ thứ hai** cho cùng một khách, điểm bị chia ra hai thẻ (đúng lỗi của bản thử nghiệm).
- Kiểm tra định dạng sai: `0912 345 678` dài 12 ký tự và có khoảng trắng, nên bị coi là số sai dạng.
- Hủy thẻ theo một cách viết sẽ để sót thẻ trùng tạo theo cách viết khác.
