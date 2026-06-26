def age_verification(age):
    if age > 18:
        return True
    else:
        age < 18
    return False

age = int(input("Enter your age:"))
если_нашли = age_verification(age)

if если_нашли:
    print("You are adult!")
else:
    print("You are not adult!")




def chisla(a,b):
    return a+b
result = chisla(3,4)
print(result)