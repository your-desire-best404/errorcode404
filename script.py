import requests

URL = "https://amc.eshiksaems.com/controller_student_module.php"

RAW_HEADERS = """
Accept: */*
Accept-Encoding: gzip, deflate, br, zstd
Accept-Language: en-US,en;q=0.9,bn;q=0.8
Cache-Control: no-cache
Connection: keep-alive
Content-Type: application/x-www-form-urlencoded; charset=UTF-8
Cookie: PHPSESSID=afsgfkmh7s6243t97vudov88rb
Origin: https://amc.eshiksaems.com
Pragma: no-cache
Referer: https://amc.eshiksaems.com/Result-Enquiry-Center
Sec-Fetch-Dest: empty
Sec-Fetch-Mode: cors
Sec-Fetch-Site: same-origin
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36
X-Requested-With: XMLHttpRequest
sec-ch-ua: "Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"
sec-ch-ua-mobile: ?0
sec-ch-ua-platform: "Windows"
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
