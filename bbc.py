import requests
from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
from selenium.webdriver.chrome.options import Options
import time
import random

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)

data = {
    "title": [],
    "description": [],
    "hourse": [],
    "country": []
}

try:
    for page in range(1, 3):
        url = f"https://www.bbc.com/news/world?page={page}"
        print(f"Opening BBC News Page {page}")
        driver.get(url)

        time.sleep(random.uniform(2, 6))  

        soup = BeautifulSoup(driver.page_source, "html.parser")


        newses = soup.select("div.sc-666b6d83-0.jSTfiy")

        for news in newses:
            titles = news.select("h2.sc-9d830f2a-3.fWzToZ")
            descriptions = news.select("p.sc-36e63c4d-0.kVgkhK")
            hourses = news.select("span.sc-1907e52a-1.iFYhEd")
            countries = news.select("span.sc-1907e52a-2.hNeWKH")

            for i in range(len(titles)):
                title = titles[i].get_text(strip=True) if i < len(titles) else "N/A"
                description = descriptions[i].get_text(strip=True) if i < len(descriptions) else "N/A"
                hourse = hourses[i].get_text(strip=True) if i < len(hourses) else "N/A"
                country = countries[i].get_text(strip=True) if i < len(countries) else "N/A"

                

                data["title"].append(title)
                data["description"].append(description)
                data["hourse"].append(hourse)
                data["country"].append(country)



                print(f"Title: {title}")
                print(f"Description: {description}")
                print(f"Hourse: {hourse}")
                print(f"Country: {country}")
                print("*")

    

    df = pd.DataFrame(data)
    df.to_csv("bbc.csv", index=False)
    df.to_excel("bbc.xlsx", index=False)

except Exception as e:
    print(f"An Exception While Scraping: {e}")

finally:
    driver.quit()
    print("Scraping Completed")
