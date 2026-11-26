number=input("please type a number ")
max_digit = (number[0])
for digit in number[1:]:
    if (digit) > max_digit:
        max_digit = int(digit)
print(max_digit)