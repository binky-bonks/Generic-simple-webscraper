import requests
from bs4 import BeautifulSoup
import pandas as pd

r = requests.get("https://quotes.toscrape.com")
soup = BeautifulSoup(r.text, "html.parser")
print(soup)

data_scraped = []

quote_boxes = soup.find_all("div", class_="quote")
#ran a loop to save scraped data in the data_scraped list
for box in quote_boxes:
    quote_text = box.find("span", class_="text").text
    author_name = box.find("small", class_="author").text

    data_scraped.append({
         "Quote" : quote_text,
         "Author": author_name
        })
#used panda to showcase the scraped data in an organized manner
df = pd.DataFrame(data_scraped)
pd.set_option("display.max_colwidth", None)
print(df)
#made it a csv file for convenience to extract data(?)
df.to_csv("quotes.csv", index=False)
