try:
    file = open("example.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File don't find.")
finally:
    file.close()