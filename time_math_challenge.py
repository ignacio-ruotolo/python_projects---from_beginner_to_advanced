# randomly generate a bunch of different math questions, ask the user those questions and then not
# let them continue until they get it correct. Also, we have to time how long it takes them to answer
# all of the questions

import random
import time

qa_pairs = [
    ("6*7=", "56"),
    ("sen(90°)=", "1"),
    ("log10=", "1"),
    ("3!=", "6"),
    ("12-17=", "-5"),
    ("3^2=", "9"),
    ("(a+b)^2=a^2+b^2?", "n")
]


def ask_question():
    pregunta, respuesta = random.choice(qa_pairs)
    while True:
        rta_user = input(f"{pregunta}")
        if rta_user != respuesta:
            print("False. Please try again.")
            continue
        else:
            print("Your answer is correct.")
        break
    qa_pairs.remove((pregunta, respuesta))


def order_questions():
    start_time = time.time()
    for _ in range(3):
        ask_question()
    end_time = time.time()  # guarda el tiempo al detenerse

    elapsed = end_time - start_time
    print(f" Tiempo transcurrido: {elapsed:.2f} segundos")

    return elapsed


print("Welcome to the time math challenge")

users_time = [0, 0]

for i, user_time in enumerate(users_time):
    print(f"It´s user{i+1} turn")
    user_time = order_questions()
    users_time[i] = user_time

min_index = users_time.index(min(users_time))
print(
    f"El usuario con menor tiempo es user{min_index} con {users_time[min_index]:.2f} segundos")
