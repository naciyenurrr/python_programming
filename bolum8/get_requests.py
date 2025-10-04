import requests
import json

response =requests.get("https://jsonplaceholder.typicode.com/posts")

sonuc=type(response)
sonuc = response.status_code
sonuc = response.headers
sonuc= response.headers["Content-Type"]
sonuc = response.text #sonuc bilgisi gelir str tipinde
posts= json.loads(response.text)
sonuc= posts[0]

for item in posts:
    if item["userId"]==1:
        print(item["title"])
#burda hepsini geziyoruz bu doğru bir arama şekli değil
#url içerisine de bazı ayıklayıcı bilgiler de vermemiz gerkiyor



# print(sonuc)

