import time
import multiprocessing
def calculate_square(numbers):
    print("Sayıların kareleri hesaplanıyor:")
    for i in numbers:
        time.sleep(0.3)
        print("Kare:", i * i)

def calculate_cube(numbers):
    print("Sayıların küpleri hesaplanıyor:")
    for i in numbers:
        time.sleep(0.3)
        print("Küp:", i * i * i)

if __name__=="__main__":
    arr=[2,4,6,8,12,56]

    t = time.time()

    p1= multiprocessing.Process(target=calculate_square,args=(arr,))
    p2= multiprocessing.Process(target=calculate_cube,args=(arr,))
    
    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print(time.time() -t)