import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

print(f"{'Product Name':50} {'Price':10} {'Rating'}")
print("-" * 80)

for book in books:
    name = book.h3.a["title"][:50]
    price = book.find("p", class_="price_color").text
    rating = book.p["class"][1]

    print(f"{name:50} {price:10} {rating}")
