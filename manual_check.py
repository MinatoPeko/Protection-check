import socket
import requests
import urllib3
from urllib.parse import urlparse

# Tắt cảnh báo SSL không an toàn
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_target():
    print("="*50)
    print("   CÔNG CỤ KIỂM TRA BẢO MẬT WEB TƯƠNG TÁC")
    print("="*50)
    user_input = input("Nhập URL hoặc Domain mục tiêu (VD: https://example.com): ").strip()
    
    if not user_input.startswith(('http://', 'https://')):
        url = 'https://' + user_input
        domain = user_input
    else:
        url = user_input
        domain = urlparse(user_input).netloc
    
    return url, domain

def scan_ports(domain):
    print(f"\n[1] Đang quét các cổng phổ biến trên: {domain}...")
    common_ports = [21, 22, 80, 443, 3306, 3389, 8080]
    for port in common_ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((domain, port))
        if result == 0:
            print(f"    [+] Cổng {port}: MỞ")
        s.close()

def check_headers(url):
    print(f"\n[2] Đang kiểm tra HTTP Security Headers cho: {url}...")
    try:
        response = requests.get(url, verify=False, timeout=10)
        headers = response.headers
        
        security_headers = {
            'Strict-Transport-Security': 'Chống tấn công MITM/SSL Stripping',
            'Content-Security-Policy': 'Chống tấn công XSS/Injection',
            'X-Frame-Options': 'Chống tấn công Clickjacking',
            'X-Content-Type-Options': 'Chống MIME sniffing',
            'Referrer-Policy': 'Kiểm soát thông tin rò rỉ qua Referrer'
        }
        
        print(f"    - Server: {headers.get('Server', 'Không rõ')}")
        for header, desc in security_headers.items():
            status = "✅ TÌM THẤY" if header in headers else "❌ THIẾU"
            print(f"    - {header:<30}: {status} ({desc})")
            
    except Exception as e:
        print(f"    [!] Lỗi khi kết nối HTTP: {e}")

def scan_paths(url):
    print(f"\n[3] Đang dò tìm các đường dẫn nhạy cảm...")
    paths = ["/robots.txt", "/.env", "/admin/", "/login/", "/config.php", "/.git/config"]
    for path in paths:
        target_path = url.rstrip('/') + path
        try:
            res = requests.get(target_path, verify=False, timeout=5, allow_redirects=False)
            if res.status_code == 200:
                print(f"    [!] TÌM THẤY: {target_path} (200 OK)")
            elif res.status_code == 403:
                print(f"    [-] Bị chặn (403): {target_path}")
        except:
            pass

def main():
    try:
        url, domain = get_target()
        
        # 1. Tra cứu IP
        try:
            ip = socket.gethostbyname(domain)
            print(f"\n[*] Địa chỉ IP của mục tiêu: {ip}")
        except:
            print("\n[!] Không thể phân giải domain.")
            return

        # Thực hiện các bước kiểm tra
        scan_ports(domain)
        check_headers(url)
        scan_paths(url)
        
        print("\n" + "="*50)
        print("HOÀN TẤT KIỂM TRA")
        print("="*50)
        
    except KeyboardInterrupt:
        print("\n[!] Đã dừng chương trình.")

if __name__ == "__main__":
    main()
