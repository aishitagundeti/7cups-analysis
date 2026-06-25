import requests
from bs4 import BeautifulSoup

url = "https://www.7cups.com/forum/WomensIssues_370/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

threads = soup.find_all("a", class_="forumThreadTitle")

for thread in threads:
    print(thread.text.strip(), "->", thread["href"])
