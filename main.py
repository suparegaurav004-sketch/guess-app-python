import random
n= random.randint(1,100)
a=-1
guesses=0
while(a != n):
    a = int(input("Enter the random number"))
    if(a>n):
        print("lesser number please")
        guesses += 1
    elif(a<n):
        print("higher number please")
        guesses += 1
        
print(f"you have gussed a number {n} in {guesses} guessed")