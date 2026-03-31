import pandas as pd
import os

def clean_wfp_data():
    input_path = "data/raw_prices.csv"
    output_path = "data/cleaned_prices.csv"

    if not os.path.exists(input_path):
        print("❌ Error: data/raw_prices.csv not found!")
        return

    df = pd.read_csv(input_path)

    # 1. Rename columns to match your Star Schema requirements
    # WFP usually uses 'item' for commodity and 'admin1' for county
    rename_map = {
        'admin1': 'county',
        'item': 'commodity',
        'market': 'market_name'
    }
    df = df.rename(columns=rename_map)

    # 2. Date Parsing
    df['date'] = pd.to_datetime(df['date'])

    # 3. Derive price_per_kg (Requirement #1 & #7)
    # WFP units are often "KG", "90 KG", or "0.5 KG"
    df['unit_val'] = df['unit'].str.extract(r'(\d+\.?\d*)').astype(float).fillna(1.0)
    df['price_per_kg'] = df['price'] / df['unit_val']

    # 4. Standardize Commodity (e.g., "Maize (white)" -> "Maize")
    df['commodity'] = df['commodity'].str.replace(r'\(.*\)', '', regex=True).str.strip()

    # 5. Drop rows with 0 or null prices
    df = df[df['price'] > 0].dropna(subset=['price'])

    df.to_csv(output_path, index=False)
    print(f"✅ Cleaned data saved to {output_path}")
    print(df[['date', 'commodity', 'price', 'price_per_kg']].head())

if __name__ == "__main__":
    clean_wfp_data()