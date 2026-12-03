import requests
def f_requests():
    r = requests.get("https://api.github.com", timeout=5)
    print(f"Requests: статус {r.status_code}")