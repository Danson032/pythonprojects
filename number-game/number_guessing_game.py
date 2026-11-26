import random

random_number= random.randint(1,100)
while True:
    try:
        choice=int(input("Guess the number between 1 and 100: "))

        if choice > random_number:
            print("Too High")
        elif choice < random_number:
            print("Too Low") 
            
        elif choice == random_number:
            print("Congartulations! You guessed the number.")
            break
    except ValueError:
            print("Please enter a valid number!")

