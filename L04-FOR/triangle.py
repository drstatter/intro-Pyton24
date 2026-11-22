num=4
for i in range(0,num+1):
    for _ in range(num-i):
        print("@", end="")
    for _ in range(i):
        print("*", end="")
    print()