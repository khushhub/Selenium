from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
query="laptop"
file=0
for i in range (1,10):
    driver.get(f"https://www.amazon.in/s?k={query}&page={i}&xpid=eJFBxJ7JW2zh4&crid=2UEOHDRN0IDLK&qid=1783768363&sprefix=laptop%2Caps%2C283&ref=sr_pg_2")

    elems=driver.find_elements(By.CLASS_NAME,"puis-card-container")
    print(f"{len(elems)} items found")
    for elem in elems:
        d=elem.get_attribute("outerHTML")
        with open(f"data/{query}_{file}.html","w", encoding="utf-8") as f:
            f.write(d)
            file+=1
    #print(ele.text)
    #print(ele.get_attribute("outerHTML"))

time.sleep(2)
driver.close()