from sqlalchemy import create_engine
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def load_to_postgres(df, db_url, table_name='fashion_data'):
    #Mengirim data ke PostgreSQL
    try:
        engine = create_engine(db_url)
        with engine.connect() as con:
            #if_exists='append' memastikan data baru menumpuk di bawah data lama
            df.to_sql(table_name, con=con, if_exists='replace', index=False)
            print("Data berhasil ditambahkan ke PostgreSQL.")
    except Exception as e:
        print(f"Gagal menyimpan ke PostgreSQL: {e}")

def load_to_gsheets(df, json_key_path, spreadsheet_id, range_name='Sheet1!A1'):
    #Mengirim data ke Google Sheets
    try:
        #Siapkan ID kredensial JSON
        SCOPES  = ['https://www.googleapis.com/auth/spreadsheets']
        creds   = Credentials.from_service_account_file(json_key_path, scopes=SCOPES)
        service = build('sheets', 'v4', credentials=creds)
        
        #Ubah DataFrame Pandas menjadi format List biasa yang dipahami Google
        values = [df.columns.values.tolist()] + df.values.tolist()
        body = {'values': values}
        
        #Masukkan ke spreadsheet
        result = service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id, 
            range=range_name,
            valueInputOption='RAW', 
            body=body
        ).execute()
        
        print(f"Data berhasil dikirim ke Google Sheets: {result.get('updatedCells')} sel terupdate.")
    except Exception as e:
        print(f"Gagal menyimpan ke Google Sheets: {e}")