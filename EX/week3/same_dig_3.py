num=int(input("plese type a number"))
first_dig=num%10
second_dig=num//10%10
third_dig=num//100
if(first_dig==second_dig+1 and second_dig==third_dig+1) or (first_dig==second_dig-1 and second_dig==third_dig-1):
    print("YES")
else:
    print("NO")
