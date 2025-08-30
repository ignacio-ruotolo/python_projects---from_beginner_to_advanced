# generate a random number, track how many times it takes the user to guess this number
import random

numero_random = random.randint(1, 9)

counter = 0

while True:

    counter += 1

    numero_user = int(input("Ingrese un número: "))

    if numero_random == numero_user:
        print("Congratulations. You guessed the numer")
        print(f"The number is {numero_random}")
        break

    elif numero_random < numero_user:
        print("Number too high, try again")

    elif numero_random > numero_user:
        print("Number too low, try again")

    else:
        print("Invalid input, try again")

print(f"It took {counter} times to guess the correct number")
