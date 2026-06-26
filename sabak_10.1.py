import zipfile
with zipfile.ZipFile("example.zip","r") as myzip:
    print(myzip.namelist())
