import requests
import sys
from colorama import Fore, Style, init

init(autoreset=True)

def check_headers(url):
    security_headers = {
        "X-Frame-Options": "Prevents Clickjacking",
        "X-XSS-Protection": "XSS Filter",
        "Content-Security-Policy": "Prevents XSS/Injection",
        "Strict-Transport-Security": "Forces HTTPS",
        "X-Content-Type-Options": "Prevents MIME Sniffing",
        "Referrer-Policy": "Controls Referrer Info",
        "Permissions-Policy": "Controls Browser Features"
    }

    try:
        print(f"\n[*] Scanning: {url}\n")
        r = requests.get(url, timeout=10, verify=False)
        
        for header, desc in security_headers.items():
            if header in r.headers:
                print(Fore.GREEN + f"[+] PRESENT  | {header}: {desc}")
            else:
                print(Fore.RED + f"[-] MISSING  | {header}: {desc}")
                
        print(f"\n[*] Server: {r.headers.get('Server', 'Not disclosed')}")
        print(f"[*] Status Code: {r.status_code}")
        
    except Exception as e:
        print(Fore.RED + f"[!] Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("\nEnter Target URL (e.g. https://example.com): ")
    
    check_headers(url)
