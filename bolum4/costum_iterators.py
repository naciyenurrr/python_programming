class MyNumbers:
    def __init__(self,start,stop):
        self.start= start
        self.stop= stop
      

    def __iter__(self):
        return self  # Kendisini döndürerek iterable olmasını sağlıyoruz
    def __next__(self):
        if self.start < self.stop:  
            val = self.start
            self.start += 1
            return val
        else:
            raise StopIteration  # Döngüyü durdurur
# iterator = iter(MyNumbers(20, 30))

# while True:
#     try:
#         print(next(iterator))
#     except StopIteration:
#         break  # Döngüyü bitir

liste2=(i for i in range(1,20)) #list comprationsu generatore çevidek () kullanarak
while True:
    try:
        print(next(liste2))
    except StopIteration:
        break

    #kgljmfvşkjv