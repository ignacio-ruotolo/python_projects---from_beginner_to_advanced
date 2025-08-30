# multiplayer game. It comes your turn and you get to roll a dice (1 to 6). If you get anything other than 1, you take that and you
# add that to the score of your turn. You can roll the dice all the times you want and you keep adding the score you get each time.
# But, if sudddenly you get a 1, your turn is over and you get 0 points. You can stop your turn whenever you want (except if you
# get a 1). We could say that the first player that totally scores 50 points, wins the game.
import random

player_score_turn = 0
player_score_round_end = 0
result_round = 0
vector_players_score = [0, 0, 0]
player1, player2, player3 = vector_players_score


def repeat_sequence(player_score_turn):
    while True:
        player_choice2 = input(
            "Do you want to continue playing this round?(y/n): ")
        if player_choice2 == "y":
            number_from_dice2 = random.randint(1, 6)
            print(f"The new number is: {number_from_dice2}")
            if number_from_dice2 in range(2, 7):
                player_score_turn += number_from_dice2
                print(f"Your score is: {player_score_turn}")
                return repeat_sequence(player_score_turn)
            else:
                print("You got a 1. Your turn is over")
                return 0

        else:
            print("You chose to pass. See you in the next round")
            return player_score_turn


def rolling_sequence():
    number_from_dice = random.randint(1, 6)
    print(f"The number is: {number_from_dice}")

    if number_from_dice in range(2, 7):
        return repeat_sequence(number_from_dice)
    else:
        print("You got a 1. Your turn is over")
        return 0


def turns_sequence():
    while True:
        player_choice = input("Do you want to roll the dice?(y/n): ")

        if player_choice == "y":
            player_score_turn = rolling_sequence()
            print(f"Your score this round is: {player_score_turn}")
            return player_score_turn
        elif player_choice == "n":
            print("No problem. We´ll wait for you some time")
            continue

        else:
            print("Invalid input. Please try again")
            continue


def rounds_sequence(player_score_round_start_parameter):
    return player_score_round_start_parameter + turns_sequence()


print("Welcome to the multiplayer game")

while True:
    for i, player_score_round_start in enumerate(vector_players_score):
        player_score_round_end = rounds_sequence(player_score_round_start)
        vector_players_score[i] = player_score_round_end
        if player_score_round_end < 50:
            print(f"El jugador {i+1} alcanzó {player_score_round_end} puntos")
            continue
        else:
            print(f"El jugador {i+1} alcanzó 50 puntos")
            exit()

# el código tiene un problema y es que sólo verifica si un jugador llegó a 50 puntos, si ese jugador decide terminar su turno, en vez de hacerlo automáticamente
