import random
print("This is a number game. Numbers are between 1 and 500. You have 10 tries. Press Q to quit.")
num= random.randint(1, 500)
for i in range(10):
    num1=int(input("Guess my number: "))
    if num1>num:
        print(f"My number is less than {num1}")
    elif num1<num:
        print(f"My number is greater than {num1}")
    elif num1==num:
        print(f"You got it on your {i+1} guess!")
        break
if i == 9:
    print("Sorry, you suck at guessing! Try again later!")