import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
print(requests.get(url).json())
