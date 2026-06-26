import zipfile
with zipfile.ZipFile("example.zip","r") as myzip:
    myzip.extractall("output.directory")