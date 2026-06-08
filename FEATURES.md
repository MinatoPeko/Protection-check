# TÓM TẮT TÍNH NĂNG PHẦN MỀM WEB SECURITY CHECKER (SYSTEM SECURITY EDITION)

---

## 1. Thu thập thông tin hạ tầng (Reconnaissance)
- **DNS Resolution**: Phân giải tên miền sang IP.
- **Port Scanning**: Kiểm tra các cổng dịch vụ phổ biến (Web, SSH, FTP, DB...).
- **Technology Stack Detection**: Tự động nhận diện Web Server (Nginx/Apache), Hệ điều hành (OS hint) và ngôn ngữ lập trình từ HTTP Headers.
- **SSL/TLS Analysis**: Phân tích phiên bản TLS, Certificate Issuer, và thời hạn hiệu lực của chứng chỉ.

## 2. Kiểm tra cấu hình bảo mật (Configuration Audit)
- **Security Headers Audit**: Kiểm tra HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy.
- **Session & IAM Security**: Phân tích chuyên sâu các thuộc tính Cookie (`HttpOnly`, `Secure`, `SameSite`) nhằm đánh giá nguy cơ tấn công Session Hijacking (Chiếm quyền điều khiển phiên).

## 3. Quét lỗ hổng tự động (Vulnerability Scanning)
- **Directory Discovery**: Quét hơn 20 đường dẫn nhạy cảm (Robots, Env, Git, Config, Backup...).
- **XSS Check**: Thử nghiệm payload `<script>` trên tham số URL để phát hiện Reflected XSS (Chuẩn OWASP A03).

## 4. Chế độ Pentest nâng cao (Pentest Mode)
- **SQL Injection**: Hỗ trợ cả **Error-based** và **Time-based Blind SQLi** (sử dụng độ trễ phản hồi SLEEP) để xác định lỗ hổng ngay cả khi server không trả về lỗi trực tiếp.
- **Clickjacking PoC**: Tự động tạo file `.html` minh chứng khả năng trang web bị nhúng vào iframe trái phép (Chuẩn OWASP A05).
- **Admin Panel Hunting**: Tự động xác định các lối vào quản trị hệ thống nhằm cảnh báo nguy cơ Broken Access Control.

## 5. Báo cáo & Chuẩn hóa (Reporting & Standards)
- **OWASP Top 10 Mapping**: Tự động ánh xạ mọi phát hiện vào các danh mục lỗ hổng chuẩn quốc tế (A01-A07:2021).
- **Thư mục `reports/`**: Quản lý tập trung báo cáo định dạng `.txt` và các t bằng chứng (Proof of Concept).

Các phương thức tấn công chính
  1. Thu thập & Nhận diện (Reconnaissance)
   * Quét Cổng (Port Scan): Tìm các dịch vụ đang mở (Web, SSH, Database).
   * Nhận diện Công nghệ (Fingerprinting): Đoán Hệ điều hành (OS), Web Server và ngôn ngữ lập trình.
   * Phân tích SSL/TLS: Kiểm tra độ an toàn của chứng chỉ và kênh truyền tin.

  2. Kiểm tra "Lá chắn" Bảo mật (Audit)
   * HTTP Headers: Kiểm tra xem thiếu các tiêu chuẩn chống tấn công trình duyệt không (HSTS, CSP...).
   * Bảo mật Phiên (Session Security): Kiểm tra Cookie có bị dễ bị đánh cắp không (thiếu cờ HttpOnly, Secure).

  3. Tấn công Tiêm mã (Injection) - Trọng tâm OWASP
   * SQL Injection (SQLi):
       * Error-based: Chèn ký tự gây lỗi để xem cấu trúc Database.
       * Time-based (Blind):* Ra lệnh cho Database "ngủ" (Sleep) để xác nhận lỗ hổng qua độ trễ.
   * Cross-Site Scripting (XSS): Chèn mã độc JavaScript để lừa trình duyệt thực thi.

  4. Dò tìm & Giả mạo (Discovery & UI)
   * Dò đường dẫn (Path Discovery): Tìm file nhạy cảm bị lộ (.env, .git, backup).
   * Clickjacking: Giả mạo giao diện bằng cách nhúng trang web vào Iframe tàng hình để lừa người dùng click.