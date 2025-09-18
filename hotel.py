import pandas as pd
import pandas as pd
import numpy as np
x = ""   # names of single users
y = ""   # names of double users
z = 0    # no of single users
r = 0    # no of double users
p = 0    # to store rooms getting occupied
while True:
    choice = input("\nDo you want to book a room? (Yes/No): ").lower()
    if choice == "no" or choice == "exit":
        print("\nBooking closed. Thank you!")

        if x:
            print("\nAll single users:")
            print(x)
        if y:
            print("\nAll double users:")
            print(y)
        break   
    a = str(input("Enter name: "))
    b = int(input("Enter age: "))
    c = int(input("Enter how many rooms: "))
    d = str(input("Enter single/double: ")).lower()
    if c == 1:
        if d == "single" or d == "Single" :
            x = x+ a
            z=z+1
            if p == 0:
                print("Your name is ",a)
                print("Your age is",b )
                print("Your room is 101")
            elif p == 101:
                print("Your name is ",a)
                print("Your age is",b )
                print("Your room is 201")
            elif p == 201:
                print("Your name is ",a)
                print("Your age is",b )
                print("Your room is 101")
            else:
                print("No single rooms available")
        elif d == "Double" or d == "double" :
            y=y+ a
            r=r+1
            if p == 0:
                print("Your name is ",a)
                print("Your age is",b )
                print("Your room is 301")
            elif p == 301:
                print("Your name is ",a)
                print("Your age is",b )
                print("Your room is 401")
                
            elif p == 401:
                print("Your name is ",a)
                print("Your age is",b )
                print("Your room is 301")
            else:
                print("No double rooms available")
        else:
            print("No rooms there")
    if d == "single" :
        print("No of single users ", z)
        print("No double rooms users")
    if d == "Double" :
        print("No of double users ", r)
        print("No single rooms users")
