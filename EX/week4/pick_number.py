import random

rand_number=random.randint(1,100)
pick=False
round=0
while not pick:
    round+=1
    user_number=int(input("pls type a number "))
    if user_number==rand_number:
        print("you win")
        pick=True
    elif user_number>rand_number:
        print("too high")
    else:
        print("too low")
print(f"you made {round} guesses")