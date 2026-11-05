num=int(input("type a four digit number "))
left_dig=num//1000
sec_left=(num//100)%10
right_dig=num%10
sec_right=(num//10)%10
#print(left_dig,sec_left,sec_right,right_dig)
left_sum=left_dig+sec_left
right_sum=right_dig+sec_right
res=(left_sum==right_sum*2)
print(f"the result is {res}")