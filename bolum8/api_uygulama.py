import requests

url = "http://api.weatherapi.com/v1/current.json"
key= "f272dd10a481470daea114415251005"

konum = input("konum: ")
response = requests.get(url, params={
    "key": key,
    "q": konum
})
sonuc = response.json()
havadurumu= sonuc["current"]["temp_c"]
print(havadurumu)