import requests
import pandas as pd
from bs4 import BeautifulSoup

URL = "https://shopee.co.id/search?keyword=ram%20ddr%204"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/113.0.0.0 Safari/537.36"
    )
}

response = requests.get(URL, headers=headers)
response.raise_for_status()  # To make errors more visible

bs4 = BeautifulSoup(response.text, "lxml")

main_section = bs4.find("div", class_="u37U8O")

print(bs4.text)