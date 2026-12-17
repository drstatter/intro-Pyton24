num=4
str=""
for i in range(1,num+1):
    for _ in range(num-i,0,-1):
        str+=" "
    for _ in range(i):
        str+="*"
    str+="\n"
for i in range(num-1,0,-1):
        for _ in range(num-i):
            str+=" "
        for _ in range(i):
            str+="*"
        str+="\n"

corect_str="   *\n  **\n ***\n****\n ***\n  **\n   *\n"
if str==corect_str:
    print("yes")
else:
    print("no")
