import requests

URL = "YOUR_REQUEST_URL"

RAW_HEADERS = """
Accept: */*
Accept-Encoding: gzip, deflate, br, zstd
Accept-Language: en-US,en;q=0.9,bn;q=0.8
Cache-Control: no-cache
Connection: keep-alive
Content-Type: application/x-www-form-urlencoded; charset=UTF-8
Origin: https://amc.eshiksaems.com
Referer: https://amc.eshiksaems.com/Result-Enquiry-Center
User-Agent: YOUR_USER_AGENT
X-Requested-With: XMLHttpRequest
"""

def parse_raw_headers(raw):
    headers = {}

    for line in raw.strip().splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            headers[key.strip()] = value.strip()

    return headers


headers = parse_raw_headers(RAW_HEADERS)

# অনুমোদিত পরীক্ষামূলক Request Body
body = "rootData=1202526020001&flagreq=profileRollCheck"

response = requests.post(
    URL,
    headers=headers,
    data=body,
    timeout=30
)

print("Status:", response.status_code)
print("Response:", response.text[:1000])
