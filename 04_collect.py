# from bs4 import BeautifulSoup
# import os

# d={'title':[1,2],'price':[3,4],'link':[1,2]}

# for file in os.listdir("data"):
#     # try:
#         with open (f"data/{file}") as f:
#             html_doc=f.read()
#         soup = BeautifulSoup(html_doc, 'html.parser')
#         t = soup.find("h2")

#         if t is None:
#             continue

#         title = t.get_text(strip=True)

#         l = t.find("a")

#         if l is None:
#             print("No link found in", file)
#             continue

#         link = "https://amazon.in" + l["href"]

#         p = soup.find("span", attrs={"class": "a-price-whole"})

#         if p is None:
#             print("No price found in", file)
#             continue

#         price = p.get_text(strip=True)

#         print(title, price, link)
#         # t=soup.find("h2")
#         # title=t.get_text()

#         # l=t.find("a")
#         # link="https://amazon.in/"+l['href']

#         # p=soup.find("span",attrs={"class":'a-price-whole'})
#         # price=p.get_text()

#         # print(title,price,link)
#     # except Exception as e:
#     #     print (e)

#     # print(soup.prettify())

from bs4 import BeautifulSoup
import os
import pandas as pd

d={'title':[],'price':[],'link':[]}
for file in os.listdir("data"):

    with open(f"data/{file}", "r", encoding="utf-8", errors="ignore") as f:
        html_doc = f.read()

    soup = BeautifulSoup(html_doc, "html.parser")

    # Title + Link
    title_div = soup.find("div", attrs={"data-cy": "title-recipe"})

    if title_div is None:
        print("No title found:", file)
        continue

    a = title_div.find("a")

    title = a.get_text(strip=True)
    link = "https://amazon.in" + a["href"]

    # Price
    p = soup.find("span", class_="a-price-whole")

    if p is None:
        print("No price found:", file)
        continue

    price = p.get_text(strip=True)
    d['title'].append(title)
    d['price'].append(price)
    d['link'].append(link)

    # print(title)
    # print(price)
    # print(link)
    print("-" * 80)


df=pd.DataFrame(data=d)
df.to_csv("data.csv")