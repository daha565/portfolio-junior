from random import randint
chisla = randint(1,100)
chislo = int(input("Угадайте число:"))
while  chislo!=chisla:
           print("Вы непопали!")
           chislo = int(input("Угадайте число:"))


print("Поздрявляем!Вы попали!")

