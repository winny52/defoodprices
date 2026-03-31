import pandas as pd
from sqlalchemy import create_engine, text
import logging
import os

# 1. Setup Logging (Requirement #7: Clean Code/Error Handling)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 2. Database Configuration
# 'winny' is your Mac username. Port 5432 is default for Homebrew Postgres.
DB_URL = "postgresql://winny@localhost:5432/food_prices_db"
def load_data():
    input_path = "data/cleaned_prices.csv"
    
    try:
        engine = create_engine(DB_URL)
        df = pd.read_csv(input_path)
        
        # --- PRE-CLEANING: Fix the Type Error ---
        # Force all categorical columns to be strings and fill empty values
        df['commodity'] = df['commodity'].astype(str).fillna('Unknown')
        df['market_name'] = df['market_name'].astype(str).fillna('Unknown')
        df['county'] = df['county'].astype(str).fillna('Unknown')
        logging.info(f"Loaded {len(df)} rows. Categorical types stabilized.")

        # --- STEP A: dim_commodity ---
        unique_comms = sorted(df['commodity'].unique())
        comm_map = {name: i+1 for i, name in enumerate(unique_comms)}
        
        dim_commodity = pd.DataFrame(list(comm_map.items()), columns=['commodity', 'commodity_id'])
        dim_commodity.to_sql('dim_commodity', engine, if_exists='replace', index=False)
        logging.info("✅ dim_commodity created.")

        # --- STEP B: dim_market ---
        # Create a combined key to handle markets with same names in different counties
        df['market_key'] = df['market_name'] + "_" + df['county']
        unique_keys = sorted(df['market_key'].unique())
        market_map = {key: i+1 for i, key in enumerate(unique_keys)}
        
        dim_market = df[['market_name', 'county', 'market_key']].drop_duplicates().copy()
        dim_market['market_id'] = dim_market['market_key'].map(market_map)
        
        # Save to SQL without the helper key
        dim_market.drop(columns=['market_key']).to_sql('dim_market', engine, if_exists='replace', index=False)
        logging.info("✅ dim_market created.")

        # --- STEP C: fact_prices (Requirement #8) ---
        # Use .map() to bring IDs into the main dataframe as REAL columns
        df['commodity_id'] = df['commodity'].map(comm_map)
        df['market_id'] = df['market_key'].map(market_map)
        
        # Select final columns and verify they exist
        cols_to_keep = ['date', 'commodity_id', 'market_id', 'price', 'price_per_kg']
        final_fact = df[cols_to_keep].copy().rename(columns={'price': 'price_kes'})
        
        final_fact.to_sql('fact_prices', engine, if_exists='replace', index=False)
        logging.info(f"✅ fact_prices loaded with {len(final_fact)} records.")
        
        print("\n🎉 ETL SUCCESS: Your Star Schema is live in PostgreSQL!")

    except Exception as e:
        logging.error(f"❌ Database load failed: {e}")
if __name__ == "__main__":
    load_data()