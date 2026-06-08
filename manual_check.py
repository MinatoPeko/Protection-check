import socket
import requests
import urllib3
import ssl
import datetime
import os
from urllib.parse import urlparse, urljoin

# Tắt cảnh báo SSL không an toàn
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class WebScanner:
    def __init__(self, target_input):
        self.target_input = target_input
        self.url, self.domain = self._format_input(target_input)
        self.results = []
        self.output_dir = "reports"
        
        # Tạo thư mục báo cáo nếu chưa tồn tại
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            
        self.report_file = os.path.join(self.output_dir, f"Scan_Report_{self.domain.replace('.', '_')}.txt")

    def _format_input(self, user_input):
        if not user_input.startswith(('http://', 'https://')):
            url = 'https://' + user_input
            domain = user_input
        else:
            url = user_input
            domain = urlparse(user_input).netloc
        return url, domain

    def log(self, message):
        print(message)
        self.results.append(message)

    def scan_dns(self):
        self.log(f"\n[*] ĐỊA CHỈ IP: ")
        try:
            ip = socket.gethostbyname(self.domain)
            self.log(f"    - {self.domain} -> {ip}")
        except:
            self.log(f"    [!] Không thể phân giải domain.")

    def scan_ports(self):
        self.log(f"\n[1] QUÉT CỔNG PHỔ BIẾN:")
        common_ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 3389, 8080]
        for port in common_ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            result = s.connect_ex((self.domain, port))
            if result == 0:
                self.log(f"    [+] Cổng {port}: MỞ")
            s.close()

    def check_ssl(self):
        self.log(f"\n[2] PHÂN TÍCH CHỨNG CHỈ SSL/TLS:")
        try:
            context = ssl.create_default_context()
            with socket.create_connection((self.domain, 443)) as sock:
                with context.wrap_socket(sock, server_hostname=self.domain) as ssock:
                    cert = ssock.getpeercert()
                    expire_date = datetime.datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                    remaining_days = (expire_date - datetime.datetime.now()).days
                    self.log(f"    - Phiên bản TLS: {ssock.version()}")
                    self.log(f"    - Nhà cấp phát: {dict(x[0] for x in cert['issuer'])['commonName']}")
                    self.log(f"    - Còn lại: {remaining_days} ngày")
        except Exception as e:
            self.log(f"    [-] Không thể lấy thông tin SSL: {e}")

    def identify_tech(self, headers):
        self.log(f"\n[3.1] NHẬN DIỆN CÔNG NGHỆ (RECONNAISSANCE):")
        server = headers.get('Server', 'Không rõ')
        powered_by = headers.get('X-Powered-By', 'Không rõ')
        self.log(f"    - Web Server: {server}")
        self.log(f"    - Công nghệ: {powered_by}")
        
        # Đoán OS từ Server header
        os_hint = "Không rõ"
        if 'Win64' in server or 'IIS' in server: os_hint = "Windows Server"
        elif 'Ubuntu' in server: os_hint = "Ubuntu (Linux)"
        elif 'CentOS' in server: os_hint = "CentOS (Linux)"
        elif 'Debian' in server: os_hint = "Debian (Linux)"
        self.log(f"    - Hệ điều hành dự đoán: {os_hint}")

    def check_session_security(self, response):
        self.log(f"\n[3.2] BẢO MẬT PHIÊN LÀM VIỆC (SESSION & IAM):")
        cookies = response.cookies
        if not cookies:
            self.log("    - Không tìm thấy Cookie được thiết lập.")
            return

        for cookie in cookies:
            self.log(f"    - Cookie: {cookie.name}")
            self.log(f"      + HttpOnly: {'✅' if cookie.has_nonstandard_attr('HttpOnly') or getattr(cookie, 'httponly', False) else '❌ (Nguy cơ XSS Stealing)'}")
            self.log(f"      + Secure:   {'✅' if cookie.secure else '❌ (Nguy cơ MitM)'}")
            self.log(f"      + SameSite: {cookie.get_nonstandard_attr('SameSite', 'Không thiết lập')}")

    def check_headers(self):
        self.log(f"\n[3] KIỂM TRA HTTP SECURITY HEADERS:")
        try:
            response = requests.get(self.url, verify=False, timeout=10)
            headers = response.headers
            security_headers = {
                'Strict-Transport-Security': 'HSTS',
                'Content-Security-Policy': 'CSP',
                'X-Frame-Options': 'X-Frame',
                'X-Content-Type-Options': 'X-Content-Type',
                'Referrer-Policy': 'Referrer'
            }
            for header, short in security_headers.items():
                status = "✅" if header in headers else "❌"
                self.log(f"    - {header:<30}: {status}")
            
            # Gọi thêm các module mới để bám sát chương trình học
            self.identify_tech(headers)
            self.check_session_security(response)
            
            return headers
        except Exception as e:
            self.log(f"    [-] Lỗi khi kiểm tra header: {e}")
            return {}

    def check_xss_basic(self):
        self.log(f"\n[4] KIỂM TRA XSS CƠ BẢN (REFLECTED - OWASP A03):")
        payload = "<script>alert('XSS')</script>"
        test_url = f"{self.url}/?search={payload}"
        try:
            res = requests.get(test_url, verify=False, timeout=10)
            if payload in res.text:
                self.log(f"    [!!!] CẢNH BÁO: Phát hiện dấu hiệu XSS tại {test_url}")
            else:
                self.log("    - Không phát hiện XSS phản hồi cơ bản qua URL.")
        except:
            self.log("    [-] Lỗi khi thực hiện kiểm tra XSS.")

    def scan_paths(self):
        self.log(f"\n[5] DÒ TÌM ĐƯỜNG DẪN NHẠY CẢM (OWASP A01/A05):")
        # Kết hợp danh sách từ vscan và bổ sung thêm
        paths = [
            "/robots.txt", "/.env", "/web.config", "/.git/config", 
            "/.vscode/settings.json", "/backup/", "/admin/", "/login/", 
            "/config.php", "/phpinfo.php", "/.htaccess", "/test/", "/dev/",
            "/api/", "/v1/", "/v2/", "/swagger.json", "/.well-known/",
            "/setup.php", "/install.php", "/backup.sql", "/db.sql"
        ]
        for path in paths:
            target_path = urljoin(self.url, path)
            try:
                res = requests.get(target_path, verify=False, timeout=5, allow_redirects=False)
                if res.status_code == 200:
                    self.log(f"    [!] TÌM THẤY: {target_path} (200 OK)")
                elif res.status_code == 403:
                    self.log(f"    [-] Bị chặn (403): {target_path}")
            except:
                pass

    def exploit_mode(self):
        print("\n" + "!"*20 + " CHẾ ĐỘ PENTEST (EXPLOITATION) " + "!"*20)
        confirm = input("[!] Bạn có chắc chắn muốn thực hiện các thử nghiệm tấn công? (y/n): ")
        if confirm.lower() != 'y':
            return

        # 1. SQL Injection Error-based & Time-based
        self.log(f"\n[!] Đang thử nghiệm SQL Injection (OWASP A03: Injection)...")
        
        # Error-based
        payloads_error = ["'", "\"", "') OR 1=1--", "' OR '1'='1"]
        found_sqli = False
        for p in payloads_error:
            test_url = f"{self.url}/?id={p}"
            try:
                res = requests.get(test_url, verify=False, timeout=5)
                errors = ["sql syntax", "mysql_fetch", "ora-", "sqlite3.error", "dynamic sql generation error"]
                if any(err in res.text.lower() for err in errors):
                    self.log(f"    [!!!] PHÁT HIỆN LỖI SQL (Error-based): Payload {p} tại {test_url}")
                    found_sqli = True
                    break
            except: pass
        
        # Time-based (Nâng cấp theo chương trình học)
        if not found_sqli:
            self.log("    - Thử nghiệm Blind SQLi (Time-based)...")
            payload_time = "' AND (SELECT 1 FROM (SELECT(SLEEP(5)))a)--"
            test_url = f"{self.url}/?id={payload_time}"
            try:
                start_time = datetime.datetime.now()
                requests.get(test_url, verify=False, timeout=10)
                duration = (datetime.datetime.now() - start_time).seconds
                if duration >= 5:
                    self.log(f"    [!!!] CẢNH BÁO: Phát hiện Blind SQLi (Time-based) tại {test_url} (Trễ {duration}s)")
                else:
                    self.log("    - Không phát hiện Blind SQLi qua tham số ID.")
            except: pass

        # 2. Clickjacking PoC Generator (OWASP A05: Security Misconfiguration)
        self.log(f"\n[!] Đang tạo file Proof of Concept cho Clickjacking...")
        poc_content = f"""
        <html>
            <head><title>Clickjacking PoC</title></head>
            <body>
                <p>Nếu bạn thấy trang web mục tiêu hiện ra bên dưới, nó có nguy cơ bị Clickjacking!</p>
                <iframe src="{self.url}" width="800" height="600" style="opacity: 0.5;"></iframe>
            </body>
        </html>
        """
        poc_file = os.path.join(self.output_dir, "clickjacking_poc.html")
        with open(poc_file, "w", encoding="utf-8") as f:
            f.write(poc_content)
        self.log(f"    [+] Đã tạo file PoC tại: {os.path.abspath(poc_file)}")

    def summarize_owasp(self):
        self.log(f"\n" + "="*20 + " TỔNG KẾT THEO CHUẨN OWASP TOP 10 " + "="*20)
        self.log("A01:2021-Broken Access Control    : Kiểm tra qua 'Dò tìm đường dẫn'")
        self.log("A02:2021-Cryptographic Failures    : Kiểm tra qua 'Phân tích SSL/TLS'")
        self.log("A03:2021-Injection                : Kiểm tra qua 'SQL Injection & XSS'")
        self.log("A05:2021-Security Misconfiguration : Kiểm tra qua 'Security Headers & Clickjacking'")
        self.log("A07:2021-Identification & Auth     : Kiểm tra qua 'Bảo mật phiên làm việc'")
        self.log("="*65)

    def run(self):
        print("="*60)
        print(f"   BẮT ĐẦU KIỂM TRA BẢO MẬT (SYSTEM SECURITY VERSION): {self.domain}")
        print("="*60)
        self.scan_dns()
        self.scan_ports()
        self.check_ssl()
        self.check_headers() # Đã tích hợp identify_tech và check_session_security
        self.check_xss_basic()
        self.scan_paths()
        
        # Hỏi xem có muốn vào chế độ Pentest không
        print("\n" + "-"*60)
        choice = input("Bạn có muốn kích hoạt 'Chế độ Pentest' (Tấn công thử nghiệm nâng cao)? (y/n): ")
        if choice.lower() == 'y':
            self.exploit_mode()
        
        self.summarize_owasp()
        
        # Lưu báo cáo
        with open(self.report_file, "w", encoding="utf-8") as f:
            f.write("\n".join(self.results))
        print(f"\n[+] Đã lưu báo cáo chi tiết vào file: {self.report_file}")
        print("\n" + "="*60)
        print("HOÀN TẤT")
        print("="*60)


if __name__ == "__main__":
    target = input("Nhập URL hoặc Domain mục tiêu: ").strip()
    if target:
        scanner = WebScanner(target)
        scanner.run()
