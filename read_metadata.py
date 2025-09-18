import pandas as pd
import zipfile

# Path to your downloaded zip
zip_path = "CORD-19-research-challenge.zip"

# Open the zip file
with zipfile.ZipFile(zip_path) as z:
    # Check the files inside
    print("Files in zip:", z.namelist())
    
    # Open only metadata.csv
    with z.open("metadata.csv") as f:
        df = pd.read_csv(f)

# Preview the data
print(df.shape)
print(df.head())

