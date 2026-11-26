end=10
for num in range(2,end+1):
    is_prime=True
    for check in range(2, num):
        if num%check==0:
            is_prime=False
            break 
    if is_prime:
        print(num, end=" ")