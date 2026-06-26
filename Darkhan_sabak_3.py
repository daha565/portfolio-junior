email = input("введите ваше электронную почту:")

index = email.find('@')

length_of_email = len(email)

print(length_of_email)

domen = email[index + 1 : length_of_email]

print(domen)






