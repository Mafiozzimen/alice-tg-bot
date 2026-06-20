import ssl, socket, http.client, json

TOKEN = "8969171575:AAGH8kNlmBrOfPtnPbim7fzhhd8Mlj6fEr8"
HOST = "api.telegram.org"
IP = "149.154.166.110"

ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

sock = socket.create_connection((IP, 443), timeout=10)
ssock = ctx.wrap_socket(sock, server_hostname=HOST)  # правильный SNI
req = f"GET /bot{TOKEN}/getMe HTTP/1.1\r\nHost: {HOST}\r\nConnection: close\r\n\r\n"
ssock.sendall(req.encode())
resp = b""
while True:
    chunk = ssock.recv(4096)
    if not chunk:
        break
    resp += chunk
ssock.close()
print(resp.decode(errors="ignore"))
