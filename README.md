# Parent Monitor

Ung dung giam sat ban phim minh bach danh cho phu huynh. Giup theo doi hoat dong go phim cua con cai voi giao dien ro rang va bao mat.

## Tinh nang

- **Giam sat ban phim minh bach**: Icon system tray luon hien thi, thong bao ro rang cho nguoi dung biet dang duoc giam sat
- **Ma hoa AES-256**: Du lieu keystroke duoc ma hoa, chi phu huynh doc duoc qua dashboard
- **Dashboard phu huynh**: Xem log theo ngay, tim kiem, xoa du lieu
- **Bao ve mat khau**: Can mat khau de mo dashboard hoac tat ung dung
- **Canh bao tu khoa**: Phat hien va canh bao khi go cac tu khoa nguy hiem (tuy chinh duoc)
- **Ghi nhan cua so**: Biet keystroke thuoc ung dung nao

## Cai dat

```bash
# Clone repo
git clone https://github.com/phuctoan123/KeyLogger.git
cd KeyLogger

# Tao virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Cai dat dependencies
pip install -r requirements.txt
```

## Su dung

```bash
python main.py
```

Lan dau chay, ung dung se yeu cau tao mat khau phu huynh.

### Cac thao tac chinh

| Thao tac | Cach thuc |
|---|---|
| Mo Dashboard | Nhan dup vao icon tray hoac click phai > "Mo Dashboard" |
| Tam dung giam sat | Click phai icon tray > "Tam dung giam sat" |
| Thoat ung dung | Click phai icon tray > "Thoat" (can mat khau) |
| Xem log | Mo Dashboard > chon ngay |
| Cai dat | Mo Dashboard > Settings |

## Cau truc du an

```
KeyLogger/
├── main.py                 # Entry point
├── config.py               # Quan ly cau hinh + mat khau
├── requirements.txt        # Dependencies
├── core/
│   ├── key_convert.py      # Chuyen doi phim → ky tu
│   ├── key_monitor.py      # Keyboard monitoring (thread rieng)
│   ├── log_manager.py      # Luu log ma hoa AES
│   └── alert_manager.py    # Canh bao tu khoa
├── ui/
│   ├── tray_icon.py        # System tray icon
│   ├── login_dialog.py     # Dialog dang nhap phu huynh
│   ├── main_window.py      # Dashboard chinh
│   └── settings_dialog.py  # Cai dat ung dung
└── tests/
    ├── test_key_convert.py
    ├── test_log_manager.py
    └── test_alert_manager.py
```

## Chay tests

```bash
python -m pytest tests/ -v
```

## Luu y bao mat

- Ung dung nay duoc thiet ke **minh bach** — luon hien thi icon tray
- Khong co co che an quy trinh hay rootkit
- Du lieu duoc ma hoa de bao ve quyen rieng tu
- Chi su dung voi muc dich giam sat con cai hop phap

## Yeu cau he thong

- Python 3.10+
- PyQt5
- pynput
- He dieu hanh: Windows / Linux / macOS
