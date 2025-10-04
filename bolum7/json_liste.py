import json
data= [
  {
  "id": 1,
  "title": "Macbook Pro",
  "price": "90000"
  }, 
  {
    "id": 2,
    "title": "Macbook Air",
    "price": "80000"
  }
]
# with open("products.json","w",encoding="utf-8") as file: #write modunda açıyoruz
#     json.dump(data,file,ensure_ascii=False,indent=2)

product={
    "id":3,
    "title":"samsung",
    "price":50000
}
with open("products.json") as file:
    products= json.load(file)

products.append(product)

with open("products.json","w",encoding="utf-8") as file: #write modunda açıyoruz
    json.dump(products,file,ensure_ascii=False,indent=2)