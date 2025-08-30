# ask the user a buck of questions and then if they give us the right answer,
# we´ll add one to their score, then at the end we´ll print what they got out of the number
# of questions, so if there was 10 questions, we´ll say hey you got 7 out of 10
# (we could also give a percentage)

print("Welcome to the quiz game")
contador = 0

while True:

    question1 = input("Was Rihanna born in the US? (y/n): ")
    if question1 == "y":
        print("False")
        break
    elif question1 == "n":
        contador += 1
        print("True. You got one point")
        break
    else:
        print("Error. Please try again")

while True:

    question2 = input("Was Selena Gomez born in the US? (y/n): ")
    if question2 == "n":
        print("False")
        break
    elif question2 == "y":
        contador += 1
        print("True. You got one point")
        break
    else:
        print("Error. Please try again")

while True:

    question3 = input("Was Justin Bieber born in the US? (y/n): ")
    if question2 == "y":
        print("False")
        break
    elif question2 == "n":
        contador += 1
        print("True. You got one point")
        break
    else:
        print("Error. Please try again")

print(f"{contador}")

percentage_correct_answers = (contador/3)*100

print(f"Game over. You´ve got {contador} points out of 3")
print(f"Percentage of correct answers: {percentage_correct_answers}%")
