# Web Security Checker - Dự án môn học Bảo mật hệ thống

Công cụ kiểm tra bảo mật trang web tích hợp (All-in-one) được viết bằng Python. Dự án này hỗ trợ đánh giá toàn diện từ hạ tầng đến các lỗ hổng ứng dụng web phổ biến (OWASP Top 10), phục vụ mục đích học tập và nghiên cứu.

## 🚀 Tính năng chính

- **Reconnaissance**: Tự động phân giải IP, quét các cổng dịch vụ (Ports) phổ biến.
- **SSL/TLS Analysis**: Kiểm tra phiên bản TLS, thông tin chứng chỉ và thời hạn hết hạn.
- **Security Header Audit**: Phân tích các HTTP Security Headers (HSTS, CSP, X-Frame-Options, v.v.).
- **Vulnerability Scanning**:
  - Dò tìm 20+ đường dẫn nhạy cảm và tệp tin cấu hình (`.env`, `.git`, `backup`, v.v.).
  - Kiểm tra lỗ hổng **Reflected XSS** cơ bản qua tham số URL.
- **Pentest Mode (Chế độ khai thác)**:
  - Kiểm tra lỗ hổng **SQL Injection (Error-based)**.
  - Tự động tạo file **Proof of Concept (PoC) cho Clickjacking**.
  - Dò tìm và kiểm tra các trang quản trị (Admin Panels).
- **Reporting**: Tự động tổng hợp và lưu báo cáo chi tiết vào thư mục riêng biệt.

## 🛠 Yêu cầu hệ thống

- Python 3.x
- Thư viện `requests` (`pip install requests`)

## 📖 Cách sử dụng

Chạy công cụ chính:
```bash
python manual_check.py
```
1. Nhập URL/Domain mục tiêu.
2. Theo dõi quá trình quét tự động.
3. Chọn `y` khi được hỏi để kích hoạt **Chế độ Pentest** nhằm thực hiện các thử nghiệm tấn công an toàn.
4. Kiểm tra kết quả trong thư mục `reports/`.

## 📁 Cấu trúc thư mục

- `manual_check.py`: Công cụ chính tích hợp toàn bộ tính năng.
- `reports/`: Thư mục tự động lưu trữ các bản báo cáo (`.txt`) và file minh chứng (`.html`).
- `FEATURES.md`: Bản tóm tắt chi tiết các tính năng phục vụ thuyết trình.
- `BAO_CAO_BAO_MAT.md`: Mẫu báo cáo kết quả tổng quát.

## ⚠️ Cảnh báo pháp lý (Disclaimer)

Dự án này chỉ được sử dụng cho mục đích học tập. Việc sử dụng công cụ này để kiểm tra các hệ thống mà không có sự cho phép của chủ sở hữu là trái pháp luật.

---
*Dự án được thực hiện cho môn học Bảo mật hệ thống - 2026*
