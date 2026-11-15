number=int(input("please type a number "))
good_numbers=range(0,101,2)
while number not in good_numbers:
    print("the number is not even range between 0 and 100")
    number=int(input("please type a number "))
print(f"your number is {number}")