import random
a=random.randint(1,1000)
b=int(input("Guess Number:"))
while b!=a:
    if a>b:
        print("Ohh! Your number is low")
    else: 
        print("Ohh! Your number is high")
    b=int(input("Enter new guess:"))
print("Congratulation! You Guess right Number.",a)
