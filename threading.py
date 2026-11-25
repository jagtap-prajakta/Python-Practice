# 1. demo threading program
from threading import Thread
def task():
    print("Thread is running")
#create thread
t= Thread(target=task)

#start thread
t.start()

#waiting for completion
t.join()
print("Main program end.")


# 2. join function program
from threading import Thread
from time import sleep
def task():
    for i in range(3):
        print(i)
        sleep(1)
t = Thread(target=task)
t.start()



# 3. time thread function program
import threading
import time
def square(num):
    print(f"Square:{num*num}")
    time.sleep(1)
def cube(num):
    print(f"Cube:{num*num*num}")
    time.sleep(2)

#Create threads using threading module thread
t1 = threading.Thread(target=square,args=(4,))
#args tasks tuple so give,after 4
t2 = threading.Thread(target=cube,args=(4,))
#t1 = threading.Thread(target=square,args=(4,))
#Start threads
t1.start()
t2.start()

#wait for completion
t1.join()
t2.join()
print("Done!")