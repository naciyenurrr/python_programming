import json

# Veritabanı yapısı
db = {
    "users": {
        "sadikturan": {
            "firstName": "Sadık",
            "lastName": "Turan"
        },
        "cinarturan": {
            "firstName": "Çınar",
            "lastName": "Turan"
        }
    },
    "products": {
        "1": {
            "title": "Macbook Air",
            "price": 70000
        },
        "2": {
            "title": "Samsung S25",
            "price": 90000
        }
    }
}



with open("db.json", "w", encoding="utf-8") as file:
    json.dump(db, file, ensure_ascii=False, indent=2)

with open("db.json") as file:
    data = json.load(file)

print(data["users"])

#güncelleme
data["users"].update(){
    "sadikturan":{
        
    }
}