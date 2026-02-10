import httpx
import běžná_vytíženost
from selectolax.parser import HTMLParser


url = "https://bakalari.sgo.cz/next/zmeny.aspx"
heders = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
}

resp = httpx.get(url, headers=heders)
html = HTMLParser(resp.text)

print(html.css_first("title").text())