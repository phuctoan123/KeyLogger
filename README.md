# Parent Monitor

Ứng dụng giám sát bàn phím minh bạch dành cho phụ huynh. Giúp theo dõi hoạt động gõ phím của con cái với giao diện rõ ràng và bảo mật.

## Tính năng

- **Giám sát bàn phím minh bạch**: Icon system tray luôn hiển thị, thông báo rõ ràng cho người dùng biết đang được giám sát
- **Mã hoá AES-256**: Dữ liệu keystroke được mã hoá, chỉ phụ huynh đọc được qua dashboard
- **Dashboard phụ huynh**: Xem log theo ngày, tìm kiếm, xoá dữ liệu
- **Bảo vệ mật khẩu**: Cần mật khẩu để mở dashboard hoặc tắt ứng dụng
- **Cảnh báo từ khoá**: Phát hiện và cảnh báo khi gõ các từ khoá nguy hiểm (tuỳ chỉnh được)
- **Ghi nhận cửa sổ**: Biết keystroke thuộc ứng dụng nào

## Cài đặt

```bash
# Clone repo
git clone https://github.com/phuctoan123/KeyLogger.git
cd KeyLogger

# Tạo virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Cài đặt dependencies
pip install -r requirements.txt
```

## Sử dụng

```bash
python main.py
```

Lần đầu chạy, ứng dụng sẽ yêu cầu tạo mật khẩu phụ huynh.

### Các thao tác chính

| Thao tác | Cách thức |
|---|---|
| Mở Dashboard | Nhấn đúp vào icon tray hoặc click phải > "Mở Dashboard" |
| Tạm dừng giám sát | Click phải icon tray > "Tạm dừng giám sát" |
| Thoát ứng dụng | Click phải icon tray > "Thoát" (cần mật khẩu) |
| Xem log | Mở Dashboard > chọn ngày |
| Cài đặt | Mở Dashboard > Settings |

## Cấu trúc dự án

```
KeyLogger/
├── main.py                 # Điểm khởi chạy
├── config.py               # Quản lý cấu hình + mật khẩu
├── requirements.txt        # Dependencies
├── core/
│   ├── key_convert.py      # Chuyển đổi phím → ký tự
│   ├── key_monitor.py      # Giám sát bàn phím (thread riêng)
│   ├── log_manager.py      # Lưu log mã hoá AES
│   └── alert_manager.py    # Cảnh báo từ khoá
├── ui/
│   ├── tray_icon.py        # System tray icon
│   ├── login_dialog.py     # Dialog đăng nhập phụ huynh
│   ├── main_window.py      # Dashboard chính
│   └── settings_dialog.py  # Cài đặt ứng dụng
└── tests/
    ├── test_key_convert.py
    ├── test_log_manager.py
    └── test_alert_manager.py
```

## Chạy tests

```bash
python -m pytest tests/ -v
```

## Lưu ý bảo mật

- Ứng dụng này được thiết kế **minh bạch** — luôn hiển thị icon tray
- Không có cơ chế ẩn quy trình hay rootkit
- Dữ liệu được mã hoá để bảo vệ quyền riêng tư
- Chỉ sử dụng với mục đích giám sát con cái hợp pháp

## Yêu cầu hệ thống

- Python 3.10+
- PyQt5
- pynput
- Hệ điều hành: Windows / Linux / macOS
