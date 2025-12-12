import random as rd

import time

print("Login page YouTube")

name=input("enter your Name: ")

mob_no=int(input("enter the mobile number: "))

password=input("Set password: ")

retype_password=input("retype_password: ")

if retype_password==password:
    print('correct password')

    print('otp is being sent to your mobile number')
    
    otp=rd.randint(1000, 9999)

    time.sleep(5)

    print("your otp is:",otp)

    enter_otp=int(input("enter otp: "))


    if enter_otp==otp:
        print("otp verified sucessfully")
    else:
        print("Invalid otp! , Try again")
else:
    print("check password")