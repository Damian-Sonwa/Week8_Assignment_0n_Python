import pandas as pd

def clean_covid_dataset(input_file="covid_data.csv", 
                        output_file="cleaned_metadata.csv", 
                        sample_size=10000):
    print("📥 Loading dataset...")
    df = pd.read_csv(input_file, low_memory=False)

    print("🧹 Cleaning dataset...")
    df = df.dropna(subset=["title", "abstract"])  # keep only rows with useful text
    df = df.drop_duplicates()

    if sample_size and sample_size < len(df):
        df = df.sample(n=sample_size, random_state=42)  # shrink dataset

    df.to_csv(output_file, index=False)
    print(f"✅ Cleaned dataset saved as {output_file} (rows: {len(df)})")

if __name__ == "__main__":
    clean_covid_dataset()

