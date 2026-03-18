import requests
Query = input("Which country's news would you like to read today? ")
API = "c2a10db803504f41b6061074e84c3760";
url = f"https://newsapi.org/v2/top-headlines?country={Query}&category=business&apiKey={API}"
print(url)
r = requests.get(url);
data = r.json();
articles = data["articles"];
for index,article in enumerate(articles):
  print(index+1,article["title"],article["url"]);
  print("\n**************************************\n")