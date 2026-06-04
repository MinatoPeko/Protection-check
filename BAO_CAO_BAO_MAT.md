# BÁO CÁO KIỂM TRA BẢO MẬT TRANG WEB

**Mục tiêu:** https://qldtbeta.phenikaa-uni.edu.vn
**Ngày thực hiện:** 04/06/2026
**Người thực hiện:** Dự án Bảo mật Hệ thống (Hỗ trợ bởi Gemini CLI)

---

## 1. Tóm tắt (Executive Summary)
Quá trình kiểm tra đã xác định được các thông tin về cơ sở hạ tầng và một số lỗ hổng cấu hình nghiêm trọng liên quan đến HTTP Security Headers. Mặc dù không phát hiện các tệp tin nhạy cảm lộ lọt công khai trong phạm vi quét hẹp, nhưng việc thiếu các lớp phòng thủ trình duyệt khiến trang web có nguy cơ đối mặt với các cuộc tấn công phía người dùng (Client-side attacks).

## 2. Thông tin hạ tầng (Infrastructure Discovery)
- **Địa chỉ IP:** 210.245.13.179
- **Hệ điều hành/Máy chủ Web:** Microsoft-IIS/10.0
- **Công nghệ sử dụng:** ASP.NET
- **Cổng mở:** 
    - 80 (HTTP)
    - 443 (HTTPS)

## 3. Danh sách lỗ hổng và Điểm yếu (Vulnerabilities Found)

### 3.1. Thiếu cấu hình HSTS (Strict-Transport-Security)
- **Mức độ:** Trung bình
- **Mô tả:** Máy chủ không gửi header HSTS, cho phép trình duyệt có thể kết nối qua HTTP không mã hóa.
- **Nguy cơ:** Tấn công SSL Stripping và Man-in-the-Middle (MITM).

### 3.2. Thiếu Header X-Frame-Options
- **Mức độ:** Trung bình
- **Mô tả:** Header này không được thiết lập để ngăn trang web bị nhúng vào `<frame>`, `<iframe>`.
- **Nguy cơ:** Tấn công Clickjacking, lừa người dùng thực hiện các hành động không mong muốn.

### 3.3. Thiếu Content Security Policy (CSP)
- **Mức độ:** Trung bình/Cao
- **Mô tả:** Không có chính sách CSP để kiểm soát các nguồn tài nguyên (scripts, images) được phép tải.
- **Nguy cơ:** Tăng khả năng thực thi thành công các cuộc tấn công Cross-Site Scripting (XSS) và Data Injection.

### 3.4. Thiếu X-Content-Type-Options: nosniff
- **Mức độ:** Thấp
- **Mô tả:** Cho phép trình duyệt tự ý đoán định định dạng tệp (MIME sniffing).
- **Nguy cơ:** Có thể dẫn đến thực thi mã độc nếu người dùng tải lên được các tệp tin có nội dung biến tướng.

---

## 4. Khuyến nghị khắc phục (Remediation)
1. **Cấu hình IIS:** Bổ sung các Header bảo mật vào tệp `web.config` hoặc cấu hình trực tiếp trên IIS Manager.
2. **Triển khai HSTS:** Ép buộc toàn bộ kết nối phải qua HTTPS.
3. **Thiết lập CSP:** Xây dựng một chính sách CSP chặt chẽ, hạn chế `unsafe-inline` và `unsafe-eval`.
4. **Cập nhật:** Đảm bảo Microsoft-IIS/10.0 luôn được cài đặt các bản vá bảo mật mới nhất từ Microsoft.

---
*Báo cáo được tạo tự động cho mục đích học tập.*
