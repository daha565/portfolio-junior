import zipfile
try:
    with zipfile.ZipFile("nonexistant.zip","r") as myzip:
        myzip.extractall()
except FileNotFoundError:
    print("archive do not find.")

