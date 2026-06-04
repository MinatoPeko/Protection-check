import socket
import requests
import urllib3

# Disable warnings for SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

target = "qldtbeta.phenikaa-uni.edu.vn"
url = f"https://{target}"

print(f"--- Đang phân tích mục tiêu: {target} ---")

# 1. Kiểm tra các cổng cơ bản
ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]
print("\n[+] Đang quét các cổng phổ biến...")
for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"    - Cổng {port}: MỞ")
    s.close()

# 2. Kiểm tra HTTP Headers
print("\n[+] Đang kiểm tra HTTP Headers...")
try:
    response = requests.get(url, verify=False, timeout=5)
    headers = response.headers
    
    interesting_headers = [
        'Server', 'X-Powered-By', 'Strict-Transport-Security', 
        'Content-Security-Policy', 'X-Frame-Options', 
        'X-Content-Type-Options', 'Referrer-Policy'
    ]
    
    for header in interesting_headers:
        val = headers.get(header, "KHÔNG TÌM THẤY")
        print(f"    - {header}: {val}")
        
except Exception as e:
    print(f"    - Lỗi khi kết nối HTTP: {e}")
