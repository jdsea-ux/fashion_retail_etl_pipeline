import unittest
import pandas as pd
from utils.transform import transform_to_DataFrame, transform_data

class TestTransform(unittest.TestCase):
    def test_transform_cleaning(self):
        #Membuat dummy raw data
        raw_data = [
            {'Title': 'Kaos ITB', 'Price': '$10.00', 'Rating': 'Rating: 4.5 / 5', 'Colors': '3 Colors', 'Size': 'Size: XL', 'Gender': 'Gender: Men'},
            {'Title': 'Unknown Product', 'Price': '$0', 'Rating': '0', 'Colors': '0', 'Size': '0', 'Gender': '0'},    #Harus dibuang
            {'Title': 'Baju Error', 'Price': 'N/A', 'Rating': 'N/A', 'Colors': 'N/A', 'Size': 'N/A', 'Gender': 'N/A'} #Harus dibuang 
        ]
        
        #Cleaning
        df       = transform_to_DataFrame(raw_data)
        df_clean = transform_data(df, exchange_rate=16000)
        
        #Verifikasi
        self.assertEqual(len(df_clean), 1)                      #Sisa baris pertama (Kaos ITB)
        self.assertEqual(df_clean.iloc[0]['Title'], 'Kaos ITB')
        self.assertEqual(df_clean.iloc[0]['Price'], 160000.0)   #10 * 16000
        self.assertEqual(df_clean.iloc[0]['Rating'], 4.5)
        self.assertEqual(df_clean.iloc[0]['Colors'], 3)
        self.assertEqual(df_clean.iloc[0]['Size'], 'XL')
        self.assertEqual(df_clean.iloc[0]['Gender'], 'Men')
        self.assertIn('timestamp', df_clean.columns)            #Pastikan kolom waktu ada

if __name__ == '__main__':
    unittest.main()