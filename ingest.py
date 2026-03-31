import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('postgresql://l//host.docker.internal:5432/foodprices_db')

def load_data():
    file_path = 'wfp_food_prices_ken.csv' 
    print("Reading CSV...")
    df = pd.read_csv(file_path)

    df['date'] = pd.to_datetime(df['date'])

    print("Uploading to PostgreSQL...")
    df.to_sql('raw_food_prices', engine, if_exists='replace', index=False)
    print("Success! Data is now in your database.")

if __name__ == "__main__":
    load_data()