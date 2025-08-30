# ask the user to make a bunch of different choices

import sys

print("Welcome to the Make Your Own Adventure Game")


def first_second_question(user_input):  # user_input es un parametro
    while True:
        if user_input == "bridge":
            print("The bridge is broken. Game over")
            sys.exit()
        else:
            print("You go into the tunnel and you meet some miners")
        user_input2 = input(
            "The miners offer you a secret card. Do you accept it or reject it?: ")
        if user_input2 in ["accept", "reject"]:
            second_response(user_input2)
            break
        else:
            print("Invalid input. Try again.")


def second_response(user_input):
    while True:
        if user_input == "accept":
            print(
                "Good choice. The card tells you to leave the tunnel and reach the hidden mountains")
            break
        else:
            print(
                "Without the card you don´t have permission to keep advancing through the tunnel")
            print("You go back to square one")
            first_second_question(user_input1)
            break


def third_question(user_input):
    while True:
        if user_input == "accept":
            print(
                "It was a trap! It was an illution created by the high altitude. Game over")
            sys.exit()
        else:
            print("You notice it is trap and you decide to enjoy the view")
            print("You finished the game. Congratulations")
            break


start = input("Do you want to start the game? (y/n): ")
if start == "y":
    while True:
        user_input1 = input(
            # user_input1, user_input2, user_input3 son argumentos para los parametros user_input
            "Do you want to cross the bridge or to enter the tunnel?: ")
        if user_input1 in ["bridge", "tunnel"]:
            first_second_question(user_input1)
            break
        else:
            print("Invalid input. Try again.")

    print("You climb the highest mountains and you see the golden treasure")

    while True:
        user_input3 = input("Do you want to open it?: ")
        if user_input3 in ["accept", "reject"]:
            third_question(user_input3)
            break
        else:
            print("Invalid input. Try again.")
elif start == "n":
    print("See you next time")
else:
    print("Invalid input. Try again.")
