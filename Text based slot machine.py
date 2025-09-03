# Text based slot machine. The user will deposit a certain amount of money. We´re then going to allow them to bet on either one, two
# or three lines of the slot machine. And then we´re going to determine if they won, so if they got any lines we´re going to multiply
# their bet by the value of the line, add that to their balance and then allow them to keep playing until they want to cash out or
# until they ran out of money.
# This is a fairly complex project because we need to do a lot of things, we need to collect the user´s deposit, we need to add that
# to their balance, we need to allow them to bet on a line or on multiple lines, we then need to see if they actually got any of these
# lines, we then need to spin the slot machine (or we probably would have done that before), we need to generate the different items
#  that are going to be in the slot machine (on the different reels), and then we need to add whatever they won back to their balance.
import random
import sys
old_balance = 0
reels = [["" for _ in range(3)] for _ in range(3)]


def verify_lines(reels_parameter):
    aciertos_vector = [0, 0, 0]
    for i, fila in enumerate(reels_parameter):
        if all(x == fila[0] for x in fila):
            print(f"La fila {i+1} tiene todos sus elementos iguales.")
            aciertos_vector[i] = 1
        else:
            pass

    if aciertos_vector == [0, 0, 0]:
        print("No hubieron lineas con todos elementos iguales en este round")
    else:
        pass
    return aciertos_vector


def spin_machine():
    simbols = ("herradura", "diamante")  # "corazon", "espadas", "campana"
    reels = [["" for _ in range(2)] for _ in range(3)]

    for i in range(3):
        for j in range(2):
            reels[i][j] = random.choice(simbols)

    for fila in reels:
        print(fila)

    verification = verify_lines(reels)
    return verification


def bet_lines(money_round_to_play_parameter):
    while True:
        print("Type the lines where you would like to bet (1/2/3): ")
        bet_lines_user = [
            int(input(f"Line {i+1} (y=1/n=0): ")) for i in range(3)]
        vector_pasajero = spin_machine()
        if vector_pasajero == [0, 0, 0]:
            return 0
        else:
            pass
        vector_diferencia = [0, 0, 0]
        for i in range(3):
            if bet_lines_user[i] and vector_pasajero[i] == 1:
                vector_diferencia[i] = 1
            else:
                pass

        suma_componentes = sum(vector_diferencia)

        if suma_componentes >= 1:
            if suma_componentes == 1:
                print(
                    f"Your prize is the money you bet x2: ${money_round_to_play*2}")
                return money_round_to_play_parameter * 2
            elif suma_componentes == 2:
                print(
                    f"Your prize is the money you bet x4: ${money_round_to_play*4}")
                return money_round_to_play_parameter * 4
            else:
                print(
                    f"Your prize is the money you bet x8: ${money_round_to_play*8}")
                return money_round_to_play_parameter * 8
        else:
            print("You have to choose at least one line. Please try again")
        continue


# main
print("Welcome to my slot machine")

while True:
    print(f"Your balance is ${old_balance}")
    variable_play = input("Do you want to play now?(y=1/n=0): ")
    if variable_play == "1":
        money_deposit = int(input("How much money do you want to add?($): "))
        new_balance = old_balance + money_deposit
        print(f"Your new balance is: {new_balance}")

        while True:
            money_round_to_play = int(input(
                "How much money do you want to use in the next round?($): "))
            if money_round_to_play <= new_balance:
                print("Alright. Good luck")
                break
            else:
                print("Invalid amount. Please try again")
            continue
        temporary_balance = new_balance - money_round_to_play
        money_round_played = bet_lines(money_round_to_play)
        next_round_balance = temporary_balance + money_round_played
        old_balance = next_round_balance
    else:
        print(
            f"See you soon. You can now collect your balance: ${old_balance}")
        sys.exit()
