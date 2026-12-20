import pandas as pd
from datetime import datetime

#Ubah list menjadi DataFrame
def transform_to_DataFrame(raw_data):
    return pd.DataFrame(raw_data)

#Fungsi utama untuk cleaning data (Asumsi Rp 16.000 = $1)
def transform_data(df, exchange_rate=16000):

    #Hapus duplikat
    df = df.drop_duplicates()

    #Hapus data invalid utama
    df = df[df['Title'] != 'Unknown Product']

    #Cleaning format kolom 
    #Price: hapus '$', konversi jadi desimal (float), ubah kurs
    df['Price'] = df['Price'].astype(str).str.replace('$', '', regex=False)
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * exchange_rate
    
    #Colors: hapus 'Colors' dan konversi jadi bilangan bulat (integer)
    df['Colors'] = df['Colors'].astype(str).str.replace(' Colors', '', regex=False)
    df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce').fillna(0).astype(int)
    
    #Rating: hapus ' / 5', konversi jadi float (Teks 'Invalid Rating')
    df['Rating'] = df['Rating'].astype(str).str.extract(r'(\d+\.\d+)')[0]
    df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')

    #Size: hapus 'Size: '
    df['Size'] = df['Size'].astype(str).str.replace('Size', '', regex=False).str.replace(':', '', regex=False).str.strip()

    #Gender: hapus 'Gender: '
    df['Gender'] = df['Gender'].astype(str).str.replace('Gender', '', regex=False).str.replace(':', '', regex=False).str.strip()
    
    #Hapus nilai null
    df = df.dropna(subset=['Title', 'Price', 'Rating', 'Colors', 'Size', 'Gender'])

    #Menambahkan timstamp (format YYYY-MM-DD HH:MM:SS)
    df['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    #Reset nomor urut baris (index) agar rapi 
    df = df.reset_index(drop=True)
    
    return df