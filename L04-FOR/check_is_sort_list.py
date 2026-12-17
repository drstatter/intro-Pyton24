def check_sorted(my_list):
    if my_list==None or len(my_list)==0:
        return True
    old=my_list[0]
    for num in my_list:
        if num<old:
            return False
        old=num
    return True


def main():
    listy = [1, 2, 3, 4]
    if check_sorted(listy):
        print("sorted")
    else:
        print("not sorted")

    listy = [1, 2, 7, 4]
    print(check_sorted(listy),"false")
main()