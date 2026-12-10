
def type_count(my_list):
    ints=0
    strings=0
    for item in my_list:
        if type(item)==int:
            ints+=1
        else:
            if type(item)==str:
                strings+=1
    return ints,strings
def main():
    listy = [3, "2", 1, "k"]
    number_ints,number_of_strings=type_count(listy)
    if number_ints >number_of_strings:
        print("more ints")
    else:
        if number_ints == number_of_strings:
            print("equal")
        else:
            print("less ints")
if __name__ == "__main__":
    main()