import os
from dotenv import load_dotenv
from utils.extract import scrape_fashion_data
from utils.transform import transform_to_DataFrame, transform_data
from utils.load import load_to_postgres, load_to_gsheets

load_dotenv()

def main():
    base_url = 'https://fashion-studio.dicoding.dev'
    gsheet_id = os.getenv('GSHEET_ID')
    json_key = os.getenv('GOOGLE_CREDENTIALS_PATH', 'google-sheets-api.json')
    db_url = os.getenv('DB_URL')

    # 1. Extract
    print("Mulai proses extract.")
    raw_data = scrape_fashion_data(base_url)

    if raw_data:
        # 2. Transform
        print("Mulai proses transform.")
        df = transform_to_DataFrame(raw_data)
        df_clean = transform_data(df, 16000)
        print(f"Data bersih siap: {len(df_clean)} baris.")

        # 3. Load
        print("Mulai proses load.")
        df_clean.to_csv('products.csv', index=False)
        if gsheet_id and os.path.exists(json_key):
            load_to_gsheets(df_clean, json_key, gsheet_id)
        if db_url:
            load_to_postgres(df_clean, db_url)
    else:
        print("Proses terhenti karena data tidak ditemukan.")

if __name__ == '__main__':
    main()
