import requests
import socket
from concurrent.futures import ThreadPoolExecutor
from ftplib import FTP

SOURCE_URL = "https://api.proxyscrape.com/v2/?request=getproxies&country=IR"
THREADS = 30
TIMEOUT = 5

FTP_HOST = "FTP_HOST"
FTP_USER = "FTP_USER"
FTP_PASS = "FTP_PASS"

OUTPUT_FILE = "iran_alive.txt"

print("Downloading proxies...")
proxies = requests.get(SOURCE_URL, timeout=20).text.splitlines()

def check(proxy):
    try:
        ip, port = proxy.split(":")
        sock = socket.create_connection((ip, int(port)), timeout=TIMEOUT)
        sock.close()
        return proxy
    except:
        return None

alive = []

with ThreadPoolExecutor(max_workers=THREADS) as exe:
    results = exe.map(check, proxies)

for r in results:
    if r:
        alive.append(r)

with open(OUTPUT_FILE, "w") as f:
    f.write("\n".join(alive))

ftp = FTP(FTP_HOST)
ftp.login(FTP_USER, FTP_PASS)

with open(OUTPUT_FILE, "rb") as f:
    ftp.storbinary(f"STOR {OUTPUT_FILE}", f)

ftp.quit()

print("Done")
