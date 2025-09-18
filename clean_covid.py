import pandas as pd
import os

def clean_covid_dataset(
    input_file="covid_data.csv",
    output_file="cleaned_metadata.csv",
    max_file_size_mb=90,  # Keep below GitHub limit
    essential_columns=None
):
    """
    Cleans the COVID-19 dataset and ensures the resulting CSV is under GitHub 100MB limit.

    Parameters:
    - input_file: original CSV file
    - output_file: cleaned CSV file
    - max_file_size_mb: target max file size
    - essential_columns: list of columns to keep
    """
    if essential_columns is None:
        essential_columns = ["title", "abstract", "publish_time", "authors"]

    print("📥 Loading dataset...")
    df = pd.read_csv(input_file, low_memory=False)
    print("🔍 Original shape:", df.shape)

    # Keep only essential columns
    df = df[[col for col in essential_columns if col in df.columns]]
    print("✅ Columns kept:", df.columns.tolist())

    # Drop missing abstracts
    if "abstract" in df.columns:
        df = df.dropna(subset=["abstract"])

    # Remove duplicates
    df = df.drop_duplicates()
    print("📉 After cleaning:", df.shape)

    # Reduce rows if the file is too large
    sample_size = len(df)
    while True:
        df_sample = df.sample(n=sample_size, random_state=42) if sample_size < len(df) else df
        df_sample.to_csv(output_file, index=False)
        file_size_mb = os.path.getsize(output_file) / (1024 * 1024)
        if file_size_mb <= max_file_size_mb:
            print(f"💾 Cleaned dataset saved as {output_file} ({file_size_mb:.2f} MB)")
            break
        # Reduce by 10% and retry
        sample_size = int(sample_size * 0.9)
        print(f"⚠️ File too large ({file_size_mb:.2f} MB). Reducing rows to {sample_size} and retrying...")

if __name__ == "__main__":
    clean_covid_dataset()

