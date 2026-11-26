num=int(input("pls type a number "))
max_digit=num%10
num=num//10
while num>0:
    if num%10>max_digit:
        max_digit=num%10
    num=num//10
print(max_digit)