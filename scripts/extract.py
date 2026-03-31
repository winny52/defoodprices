import pandas as pd
import os

def extract():
    # Path to your existing file
    input_file = "wfp_food_prices_ken.csv" 
    output_dir = "data"
    output_file = os.path.join(output_dir, "raw_prices.csv")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Load the CSV
    # WFP files often have a second row of metadata tags (#date, etc.)
    # We skip the second row (index 1) to get clean data
    df = pd.read_csv(input_file, skiprows=[1]) 
    
    df.to_csv(output_file, index=False)
    print(f"✅ Successfully moved {input_file} to {output_file}")

if __name__ == "__main__":
    extract()