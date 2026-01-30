import requests
import json
# query=input("About which type of news you want to know ? ->")
# country=input("Enter which country news do you want to know:")
response=requests.get("https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=e104e84aa43f434eb82df93752d196a0")
# print(response.status_code)
# print(response.text) # print in form os string
news=json.loads(response.text) # return the news in dictionary form
print("total no of news:",news["totalResults"]) # print the toatl number of news 
# print(news["articles"]) 
# print(news)
# for i in range(5):
article=news["articles"]
print(article[0]["title"])
print(article[0]["description"])
# print("---------------------------------------")