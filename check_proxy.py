import asyncio
import httpx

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

async def check(p):
    try:
        async with httpx.AsyncClient(proxies=p, timeout=5) as c:
            r = await c.get("https://api.telegram.org/bot8969171575:AAGH8kNlmBrOfPtnPbim7fzhhd8Mlj6fEr8/getMe")
            if r.status_code == 200:
                print(f"РАБОТАЕТ: {p}")
                return True
    except:
        pass
    return False

async def main():
    for p in PROXIES:
        if await check(p):
            return
    print("НИЧЕГО")

asyncio.run(main())
