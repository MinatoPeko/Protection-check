# BÁO CÁO KIỂM TRA BẢO MẬT TRANG WEB (MẪU)

**Mục tiêu:** [Nhập URL tại đây]
**Ngày thực hiện:** [Ngày/Tháng/Năm]
**Người thực hiện:** [Tên của bạn]

---

## 1. Tóm tắt kết quả (Executive Summary)
[Viết tóm tắt ngắn gọn về tình trạng bảo mật tổng thể của trang web sau khi quét].

## 2. Thông tin hạ tầng
- **IP Address:** [Nhập IP]
- **Web Server:** [VD: IIS 10.0, Nginx, Apache]
- **SSL/TLS:** [Phiên bản TLS, tình trạng chứng chỉ]
- **Cổng mở:** [VD: 80, 443, 3389]

## 3. Phân tích lỗ hổng (Vulnerability Analysis)

### 3.1. Thiếu Security Headers
- **Mô tả:** [Liệt kê các Header còn thiếu như HSTS, CSP, X-Frame-Options].
- **Mức độ:** Trung bình.
- **Minh chứng:** [Chèn ảnh chụp màn hình từ báo cáo .txt].

### 3.2. Lỗ hổng XSS & SQL Injection
- **Kết quả:** [Phát hiện hay không phát hiện? Payload nào đã được sử dụng?]
- **Mức độ:** Cao (nếu có).

### 3.3. Clickjacking
- **Kết quả:** [Có thể nhúng vào iframe hay không?]
- **Minh chứng:** Sử dụng file PoC được tạo tự động (`clickjacking_poc.html`).

### 3.4. Lộ lọt đường dẫn nhạy cảm
- **Kết quả:** [Tìm thấy file .env, robots.txt hay thư mục /admin/ không?]

## 4. Khuyến nghị khắc phục
- [Khuyến nghị 1: Cấu hình Header]
- [Khuyến nghị 2: Cập nhật bản vá]
- [Khuyến nghị 3: Phân quyền thư mục]

---
*Phụ lục: Chi tiết kết quả quét xem tại file báo cáo trong thư mục `reports/`.*
