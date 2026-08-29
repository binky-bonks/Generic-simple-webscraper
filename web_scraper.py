import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

web_url="https://quotes.toscrape.com"
current_url = web_url


data_scraped = []

while current_url:
    web_page = requests.get(current_url) 
    soup = BeautifulSoup(web_page.text, "html.parser")

    quote_box = soup.find_all("div", class_="quote")
    for box in quote_box:
        quote = box.find("span", class_="text").text
        author_name = box.find("small", class_="author").text

        data_scraped.append({
            "Quote":quote,
            "Author Name":author_name
        })

        try:
            current_url = web_url +  soup.select_one("li.next a").get("href")  
            time.sleep(1)
        except (AttributeError, TypeError):
            current_url = None

df = pd.DataFrame(data_scraped)
pd.set_option("display.max_colwidth", None)
print(f"\nSuccessfully collected {len(df)} quotes across all pages!")
df.to_csv("quotes.csv", index=False)
