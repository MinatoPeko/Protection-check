# TÓM TẮT TÍNH NĂNG PHẦN MỀM WEB SECURITY CHECKER

---

## 1. Thu thập thông tin hạ tầng (Reconnaissance)
- **DNS Resolution**: Phân giải tên miền sang IP.
- **Port Scanning**: Kiểm tra các cổng 21, 22, 23, 25, 53, 80, 110, 443, 3306, 3389, 8080.
- **SSL/TLS Analysis**: Phân tích phiên bản TLS, Certificate Issuer, và thời hạn hiệu lực của chứng chỉ.

## 2. Kiểm tra cấu hình bảo mật (Configuration Audit)
Kiểm tra sự hiện diện của các Security Headers nhằm phòng chống các cuộc tấn công phía máy khách:
- HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy.

## 3. Quét lỗ hổng tự động (Vulnerability Scanning)
- **Directory Discovery**: Quét hơn 20 đường dẫn nhạy cảm phổ biến (Robots, Env, Git, Config, Backup...).
- **XSS Check**: Thử nghiệm payload `<script>` trên tham số URL để phát hiện Reflected XSS.

## 4. Chế độ Pentest nâng cao (Pentest Mode)
- **SQL Injection**: Kiểm tra lỗi SQL dựa trên phản hồi của máy chủ khi chèn ký tự đặc biệt.
- **Clickjacking PoC**: Tự động tạo file `.html` minh chứng khả năng trang web bị nhúng vào iframe trái phép.
- **Admin Panel Hunting**: Tự động xác định các lối vào quản trị hệ thống.

## 5. Quản lý kết quả chuyên nghiệp
- **Thư mục `reports/`**: Tự động phân loại và lưu trữ mọi kết quả quét.
- **Báo cáo định dạng `.txt`**: Dễ dàng đọc, lưu trữ và đính kèm vào hồ sơ dự án.

---
*Dự án được tối ưu hóa cho bài tập lớn môn Bảo mật hệ thống.*
