import random

otp = random.randint(1000 , 9999)
print("Your OTP is: " ,  otp)
print("Dont share this with anyone")

user = int(input("Enter OTP:  " ))
if user == otp:
    print("Correct! Welcome")
else:
    print("Wrong OTP! Try again")
