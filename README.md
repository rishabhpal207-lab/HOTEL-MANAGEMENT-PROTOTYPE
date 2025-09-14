# HOTEL-MANAGEMENT-PROTOTYPE
Basic hotel management code using python idle
import pandas as pd
import numpy as np
x=" "  # to store names of single users
z=0 #z is no of single users
y=" " # to store names of double users
r=0 # to store no of double users
p=0 #to store rooms getting occupied
while True:
    choice = input("\nDo you want to book a room? (Yes/No): ").lower()
    if choice == "no" or choice == "exit":
        print("\nBooking closed. Thank you!")
        if x!= " " :
            print("All single users ", sep=",")
            print(x)
        if y!= " " :
            print("All double users ", sep=",")
            print(y)
    break    
    a=str(input("Enter name: "))
    b=int(input("Enter age: "))
    c=int(input("Enter how many rooms: "))
    d=str(input("Enter single/double: "))
    e=['101','201','301','401']
    e=pd.DataFrame()
    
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





    

    
     
            
            
            
            


    

    
     
            
            
            
            
            
