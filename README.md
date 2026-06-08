# Web Security Checker - System Security Edition

Công cụ kiểm tra bảo mật trang web tích hợp (All-in-one) chuyên sâu, được tối ưu hóa cho chương trình học **Bảo mật hệ thống**. Dự án hỗ trợ đánh giá toàn diện từ hạ tầng, cấu hình đến các lỗ hổng ứng dụng web theo chuẩn quốc tế (OWASP Top 10).

## 🚀 Tính năng chính (Phiên bản Nâng cấp)

- **Advanced Reconnaissance**: 
  - Tự động phân giải IP, quét cổng dịch vụ.
  - **Technology Stack Detection**: Nhận diện Web Server, Hệ điều hành và ngôn ngữ lập trình.
- **SSL/TLS & Cryptography Analysis**: Kiểm tra phiên bản giao thức, chứng chỉ số và độ bảo mật kênh truyền.
- **Configuration & IAM Audit**: 
  - Phân tích HTTP Security Headers.
  - **Session Security Analysis**: Kiểm tra chi tiết các flag của Cookie (`HttpOnly`, `Secure`, `SameSite`) để chống Session Hijacking.
- **Vulnerability Scanning**:
  - Dò tìm 20+ đường dẫn nhạy cảm và tệp tin cấu hình (`.env`, `.git`, v.v.).
  - Kiểm tra lỗ hổng **Reflected XSS** (Chuẩn OWASP A03).
- **Pentest Mode (Chế độ khai thác chuyên sâu)**:
  - **SQL Injection**: Hỗ trợ cả **Error-based** và **Time-based Blind SQLi** (kỹ thuật tấn công dựa trên độ trễ).
  - Tự động tạo file **Proof of Concept (PoC) cho Clickjacking**.
  - Dò tìm các trang quản trị (Admin Panels).
- **Reporting & Standards**: 
  - Tự động ánh xạ kết quả vào **OWASP Top 10 Mapping**.
  - Lưu trữ báo cáo tập trung trong thư mục `reports/`.

## 🛠 Yêu cầu hệ thống

- Python 3.x
- Thư viện `requests` (`pip install requests`)

## 📖 Cách sử dụng

Chạy công cụ chính:
```bash
python manual_check.py
```
1. Nhập URL/Domain mục tiêu (Ví dụ: `https://example.com`).
2. Theo dõi quá trình kiểm tra tự động các lớp hạ tầng và cấu hình.
3. Chọn `y` khi được hỏi để kích hoạt **Chế độ Pentest** nhằm thực hiện các thử nghiệm tấn công nâng cao.
4. Kiểm tra báo cáo chi tiết và bằng chứng (PoC) trong thư mục `reports/`.

## 📁 Cấu trúc thư mục

- `manual_check.py`: Công cụ chính tích hợp toàn bộ logic xử lý.
- `reports/`: Thư mục tự động lưu trữ các bản báo cáo (`.txt`) và file minh chứng (`.html`).
- `FEATURES.md`: Tóm tắt chi tiết các tính năng dành cho thuyết trình.
- `BAO_CAO_BAO_MAT.md`: Mẫu báo cáo nộp bài.

## ⚠️ Cảnh báo pháp lý (Disclaimer)

Dự án này chỉ được sử dụng cho mục đích học tập và nghiên cứu hợp pháp. Việc sử dụng công cụ này để kiểm tra các hệ thống mà không có sự cho phép của chủ sở hữu là trái pháp luật và vi phạm đạo đức nghề nghiệp an ninh mạng.

---
*Dự án thực hiện cho môn học Bảo mật hệ thống - Phiên bản chuyên sâu 2026*
---
