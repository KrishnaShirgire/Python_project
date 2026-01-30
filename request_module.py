# ********reuest module***********
# used send response and handle requests of http,also used to interact with web-services,APIs,other http based resources

import requests
# 1. requests.get(url) -> A basic GET request is used to fetch data from a URL
# response=requests.get("https://newsapi.org/")
# print(response.status_code) # it tells weather the requests is successful or not ->200(successful)
# print(response.text) # returns the text data of the server

# j_data={"name":"krishna","age":20}
# response=requests.post("https://newsapi.org/",json=j_data)
# print(response.status_code)
# print(response.json())

# post requests -> used to send data to the server
# data = {'username': 'myuser', 'password': 'mypassword'}
# response = requests.post("https://newsapi.org/", data=data)

# print(response.status_code)
# print(response.text)


response=requests.get("https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=e104e84aa43f434eb82df93752d196a0")
print(response.status_code)
print(response.text)