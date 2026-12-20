import unittest
import pandas as pd
import os

class TestLoad(unittest.TestCase):
    def test_csv_creation(self):
        #Membuat dummy DataFrame yang menyerupai format akhir
        dummy_data = {
            'Title': ['Kaos'], 'Price': [160000.0], 'Rating': [4.5], 
            'Colors': [3], 'Size': ['XL'], 'Gender': ['Men'], 'timestamp': ['2026-05-13 10:00:00']
        }
        df = pd.DataFrame(dummy_data)
        
        #Menyimpan ke CSV
        test_filename = 'test_products.csv'
        df.to_csv(test_filename, index=False)
        
        #Verifikasi (data tersimpan di lokal)
        self.assertTrue(os.path.exists(test_filename))
        
        #Menghapus dummy agar tidak menumpuk tiap kali di-run
        if os.path.exists(test_filename):
            os.remove(test_filename)

if __name__ == '__main__':
    unittest.main()