import random

участники = ["darkhan","arman","miras","bekzat"]
команды = ["team1","team2"]

for участник in участники:
    команда = random.choice(команды)
    print(f"{участник} попал в {команда}")