
LOW_NUM=5
HIGH_NUM=9
num1=int(input("type a number"))
num2=int(input("type a number"))
message=""
if LOW_NUM<num1+num2<HIGH_NUM:
    message="3"
if LOW_NUM<num1<HIGH_NUM and LOW_NUM<num2<HIGH_NUM:
    message="2"
if (LOW_NUM<num1<HIGH_NUM and (num2>HIGH_NUM or num2<LOW_NUM)
        or LOW_NUM<num2<HIGH_NUM and (num1>HIGH_NUM or num1<LOW_NUM)):
    message="1 "+message
if message=="":
    message="4"
print(message)
