import os
import time
os.system('echo "Learning module initialized."')
os.system('clear')
print("==================================================================================================\n")
password = input("Enter the learning module password: ")
start = time.time()
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+[]{}|;:',.<>?/`~ "
guess = []
for val in range(len(password)):
     while True:
         a =[i for i in chars]
     for y in range(val):
        a = [x + i for i in chars for x in a]
        guess = guess + a
        if password in guess:
            break
        end = time.time()
        clock =str(end - start)
        os.system('clear')
        print("Your password is: " + password)
        print("Time taken to crack the password: " + clock + " seconds")





print("\n\n===================================================================================================\n\n")