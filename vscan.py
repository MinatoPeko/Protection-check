import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

target_url = "https://qldtbeta.phenikaa-uni.edu.vn"

# Danh sách các đường dẫn nhạy cảm phổ biến
sensitive_paths = [
    "/robots.txt",
    "/.env",
    "/web.config",
    "/.git/config",
    "/.vscode/settings.json",
    "/backup/",
    "/admin/",
    "/login/",
    "/config.php",
    "/phpinfo.php",
    "/.htaccess",
    "/test/",
    "/dev/"
]

print(f"--- Đang quét các đường dẫn nhạy cảm trên: {target_url} ---")

for path in sensitive_paths:
    url = f"{target_url}{path}"
    try:
        # Use allow_redirects=False to see the actual response code of the path
        response = requests.get(url, verify=False, timeout=5, allow_redirects=False)
        
        if response.status_code == 200:
            print(f"[!] TÌM THẤY: {url} (Status: 200)")
        elif response.status_code == 403:
            print(f"[-] Bị từ chối (403): {url}")
        elif response.status_code == 301 or response.status_code == 302:
            print(f"[?] Redirect ({response.status_code}): {url} -> {response.headers.get('Location')}")
            
    except Exception as e:
        pass

print("\n--- Hoàn tất quét đường dẫn ---")
