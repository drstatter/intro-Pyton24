end=204
for num in range(2,end+1):
    is_prime=True
    check=2
    while is_prime and check<num:
        if num%check==0:
            is_prime=False
        else:
            check+=1
    if is_prime:
        print(num, end=" ")