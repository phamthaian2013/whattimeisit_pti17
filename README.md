# What time is it? — Bản đồng hồ hoạt động thực tế

## Chạy project

Yêu cầu: Python 3.10 trở lên và PyQt6. Giải nén toàn bộ project, mở terminal tại thư mục chứa `main.py`, sau đó chạy:

```bash
python -m pip install -r requirements.txt
python main.py
```

Tài khoản demo: nhập email bất kỳ không để trống, mật khẩu `mindx123` (giữ nguyên cơ chế demo của project gốc). OTP demo: `710197`. Chưa có xác thực tài khoản hoặc gửi email thực tế.

## Các chức năng

- **Home:** giờ địa phương lấy từ hệ điều hành, đồng hồ kim và số của Paris, London, Tokyo (múi giờ IANA, bao gồm giờ mùa hè nếu có). Nút Timer/Stopwatch trên Home sử dụng cùng trạng thái với trang riêng.
- **Timer:** nhập giờ/phút/giây, Start, Pause, Resume, Reset. Mặc định 10 phút; Reset quay về thời lượng đã chọn. Vòng tròn hiển thị thời gian còn lại; thông báo và tiếng beep khi hết giờ. Preset bắt đầu ngay; danh sách Recent có thể nhấp đúp để chạy lại. Recent được lưu trong phiên làm việc, chưa lưu xuống đĩa.
- **Stopwatch:** Start, Pause, Resume, Reset và Lap. Lap lưu thời gian từng vòng và tổng thời gian; thống kê Best/Last/Average lap. Reset xóa các lap.
- **Alarm:** giữ giao diện demo gốc và kết nối nút điều hướng; chưa triển khai tính năng báo thức.

## Cấu trúc code

- `gui/trangchu.ui`, `gui/timer.ui`, `gui/stopwatch.ui`: giao diện Qt Designer, sử dụng widget chuẩn. `gui/stopwacth.ui` là bản sao để tương thích tên file sai chính tả trong project gốc.
- `main.py`: kết nối nút bấm, điều hướng `QStackedWidget`, dùng `QTimer` để cập nhật UI và `QPainter` để vẽ đồng hồ kim/vòng đếm ngược. Không dùng ảnh demo cho ba trang đồng hồ.
- `clock_logic.py`: đo thời gian bằng `time.monotonic()` thay vì cộng dồn mỗi lần QTimer chạy, tránh sai số tích lũy do event loop.
- `test_clock_logic.py`: kiểm thử logic mà không cần Qt.

Chạy kiểm thử:

```bash
python -m unittest -v test_clock_logic
```

Đã kiểm tra 5 unit test, cú pháp Python, XML và tên các widget được liên kết trong code. Môi trường chỉnh sửa không có PyQt6 và không cài thêm được, nên chưa kiểm thử trực tiếp cửa sổ GUI. Hãy chạy `main.py` trên máy có PyQt6 để xác nhận giao diện và tương tác thực tế.
