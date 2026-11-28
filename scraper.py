import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://ketabchi.com/"
card_class = "ketabchi-izq1cs"

def fetch_page():
    return requests.get(url, headers={"User-Agent": "Mozilla/5.0"})

def parse_page(html_text):
    soup = BeautifulSoup(html_text, "html.parser")
    cards = soup.find_all("div", class_=card_class)
    results = []
    for card in cards:
        title_tag = card.find("span", class_="MuiTypography-subtitleMd")
        title = title_tag.get_text(strip=True) if title_tag else "ندارد"
        img_tag = card.find("img")
        img_url = urljoin(url, img_tag.get("src")) if img_tag and img_tag.get("src") else "ندارد"
        results.append({"title": title, "image": img_url})
    return results

def main():
    response = fetch_page()
    if response.status_code != 200:
        print(f"Failed to fetch page: {response.status_code}")
        return
    for item in parse_page(response.text):
        print("-", item["title"])
        print("  تصویر:", item["image"])
        print()

if __name__ == "__main__":
    main()
