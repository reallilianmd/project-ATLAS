from duckduckgo_search import DDGS
import socket

# Example: Checking your local machine's IP on the network
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)
print(f"Hostname: {hostname}, Local IP: {local_ip}")

results = DDGS().text("youtube", max_results=5)
for r in results:
    print(r["title"], r["href"])
