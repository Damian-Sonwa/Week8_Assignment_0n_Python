import zipfile

zip_path = "CORD-19-research-challenge.zip"

with zipfile.ZipFile(zip_path) as z:
    files = z.namelist()
    print("Files in zip:")
    for f in files:
        print(f)


