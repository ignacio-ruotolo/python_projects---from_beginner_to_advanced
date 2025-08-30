# ask the user a buck of questions and then if they give us the right answer,
# we´ll add one to their score, then at the end we´ll print what they got out of the number
# of questions, so if there was 10 questions, we´ll say hey you got 7 out of 10
# (we could also give a percentage)

print("Welcome to the quiz game")

consignas = [                                           # lista
    ("Was Rihanna born in the US? (y/n): ", "n"),
    ("Was Selena Gomez born in the US? (y/n): ", "y"),
    ("Was Justin Bieber born in the US? (y/n): ", "n"),
]

contador = 0

for pregunta, respuesta_correcta in consignas:
    while True:
        respuesta = input(pregunta).strip().lower()
        if respuesta in ["y", "n"]:
            if respuesta == respuesta_correcta:
                contador += 1
                print("Correct. You got one point")
            else:
                print("Incorrect")
            break
        else:
            print("Error. Please try again")

print(f"{contador}")

percentage_correct_answers = (contador/3)*100

print(f"Game over. You´ve got {contador} points out of 3")
print(f"Percentage of correct answers: {percentage_correct_answers}%")
