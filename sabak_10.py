import zipfile

with open("file1.txt", "w") as f:
    f.write("текст 1")

with open("file2.txt", "w") as f:
    f.write("текст 2")

with zipfile.ZipFile("example.zip", "w") as myzip:
    myzip.write("file1.txt")
    myzip.write("file2.txt")


