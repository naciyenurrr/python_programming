# def sayi_uret():
#     sayi=0
#     while True:
#         yield sayi**2
#         sayi+=1

# generator= sayi_uret()
# for i in generator:
#     print(i)

# def fibonacci(n):
#     if n <=0:
#         return 0
#     elif n ==1:
#         return 1
#     else:
#         return fibonacci(n-1)+ fibonacci(n-2)
    
# print(fibonacci(4))
# bunu generator ile tanımlayabiliriz
def fin_gen(max):
    a,b = 0,1
    count=0
    while count <= max:
        a,b=b,a+b
        yield b
        count +=1

# for i in fin_gen(8994454):
#     print(i)

#sayın cummvskdknbhsdl
