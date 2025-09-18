import pandas as pd

def clean_covid_dataset(input_file="covid_data.csv", output_file="cleaned_metadata.csv", sample_size=10000):
    """
    Cleans the COVID-19 dataset for Streamlit exploration.
    
    Steps:
    - Load dataset
    - Keep useful columns
    - Remove duplicates and empty rows
    - Extract year from publish_time
    - Take a random sample (default: 10,000 rows)
    - Save cleaned dataset
    """
    print("📥 Loading dataset...")
    df = pd.read_csv(input_file, low_memory=False)

    print("🔍 Original shape:", df.shape)

    # Keep only relevant columns (add 'journal' if exists)
    keep_columns = ["title", "abstract", "publish_time", "authors", "journal"]
    df = df[[col for col in keep_columns if col in df.columns]]

    print("✅ Columns kept:", df.columns.tolist())

    # Drop missing abstracts
    if "abstract" in df.columns:
        df = df.dropna(subset=["abstract"])

    # Remove duplicates
    df = df.drop_duplicates()

    # Extract year from publish_time
    if "publish_time" in df.columns:
        df['year'] = pd.to_datetime(df['publish_time'], errors='coerce').dt.year

    print("📉 After cleaning:", df.shape)

    # Take a sample if dataset is still too large
    if sample_size and len(df) > sample_size:
        df = df.sample(n=sample_size, random_state=42)
        print(f"✂️ Dataset sampled to {sample_size} rows.")

    # Fill missing journal with "Unknown" if column exists
    if "journal" in df.columns:
        df['journal'] = df['journal'].fillna("Unknown")

    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"💾 Cleaned dataset saved as {output_file}")

    return df

if __name__ == "__main__":
    clean_covid_dataset()
