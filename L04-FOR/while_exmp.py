num=int(input("enter the number "))
for x in range(0,num-1,2):
    print(x,end=",")
if num%2==0:
    print(num)
else:
    print(num-1)
