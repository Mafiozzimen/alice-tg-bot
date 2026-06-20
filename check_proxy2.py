import requests

PROXIES = [
    "socks5://98.188.47.132:4145",
    "socks5://199.102.104.70:4145",
    "socks5://184.182.240.12:4145",
    "socks5://72.207.33.64:4145",
    "socks5://98.170.57.231:4145",
    "socks5://184.170.251.30:4145",
    "socks5://139.59.105.64:1080",
    "socks5://213.188.215.27:1080",
    "socks5://165.154.227.39:1080",
    "socks5://220.158.234.84:1080",
    "socks5://67.201.58.190:4145",
]

for p in PROXIES:
    try:
        r = requests.get("https://api.telegram.org", proxies={"https": p, "http": p}, timeout=5)
        if r.status_code < 400:
            print(f"РАБОТАЕТ: {p}")
            break
    except:
        pass
else:
    print("НИЧЕГО НЕ РАБОТАЕТ")
