def string_with_k(my_list):
    count = 0
    for word in my_list:
        if "k" in word:
            count += 1
    return count

def main():
    listy = ["ko", "aK", "bsdf", "kck"]
    print(string_with_k(listy),2)
main()
