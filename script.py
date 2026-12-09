
import json
from pathlib import Path
from bs4 import BeautifulSoup

# ==========================
# CONFIGURATION
# ==========================

START_ROLL = 1202526020001
TOTAL_ROLLS = 10

INPUT_FILE = "responses.json"
OUTPUT_FILE = "data.txt"

# Raw request headers reference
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
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36
X-Requested-With: XMLHttpRequest
"""

# ==========================
# NAME EXTRACTION
# ==========================

def extract_name(response):
    soup = BeautifulSoup(response, "html.parser")
    labels = soup.find_all("label")

    for label in labels:
        if label.get_text(strip=True).lower() == "name :":
            parent = label.parent

            if parent:
                value = parent.find_next_sibling("div")

                if value:
                    name = value.find("label")
                    if name:
                        return name.get_text(strip=True)

    return "Not Found"


# ==========================
# GENERATE OUTPUT
# ==========================

def main():
    if not Path(INPUT_FILE).exists():
        print("Response file not found!")
        return

    data = json.loads(
        Path(INPUT_FILE).read_text(encoding="utf-8")
    )

    results = []

    for item in data[:TOTAL_ROLLS]:
        roll = item["roll"]
        name = extract_name(item["response"])

        results.append(f"{roll} - {name}")
        print(f"{roll} - {name}")

    Path(OUTPUT_FILE).write_text(
        "\n".join(results),
        encoding="utf-8"
    )

    print("\nCompleted:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
