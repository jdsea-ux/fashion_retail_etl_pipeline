import unittest
from unittest.mock import patch, Mock
import requests
from utils.extract import scrape_fashion_data

class TestExtract(unittest.TestCase):
    @patch('utils.extract.requests.get')
    def test_scrape_success(self, mock_get):
        #Membuat dummy HTML yang menyerupai struktur web
        mock_html = '''
        <div class="collection-card">
            <h3 class="product-title">Kaos Mock ITB</h3>
            <span class="price">$15.00</span>
            <p>3 Colors</p>
            <p>Rating: 4.8 / 5</p>
            <p>Size: XL</p>
            <p>Gender: Men</p>
        </div>
        '''
        
        #Mengatur skenario agar loop while tidak berjalan 50 kali
        mock_response_1 = Mock()
        mock_response_1.text = mock_html                     #Halaman 1 ada isinya
        mock_response_1.raise_for_status.return_value = None
        
        mock_response_2 = Mock()
        mock_response_2.text = '<html><body></body></html>'  #Halaman 2 kosong, memicu break
        mock_response_2.raise_for_status.return_value = None
        
        #Menerapkan skenario ke dalam mock
        mock_get.side_effect = [mock_response_1, mock_response_2]
        
        #Eksekusi fungsi dengan URL dummy dan verifikasi
        result = scrape_fashion_data('http://url-dummy.com')
        
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['Title'],  'Kaos Mock ITB')
        self.assertEqual(result[0]['Price'],  '$15.00')
        self.assertEqual(result[0]['Colors'], '3 Colors')
        self.assertEqual(result[0]['Rating'], 'Rating: 4.8 / 5')
        self.assertEqual(result[0]['Size'],   'Size: XL')
        self.assertEqual(result[0]['Gender'], 'Gender: Men')

    @patch('utils.extract.requests.get')
    def test_error_handling(self, mock_get):
        #Simulasi server down atau internet mati
        mock_get.side_effect = requests.exceptions.RequestException("Koneksi Terputus")
        result = scrape_fashion_data('http://url-dummy.com')
        
        #Verifikasi (fungsi harusnya tidak crash, masuk ke blok except, dan mengembalikan list kosong)
        self.assertEqual(result, [])

if __name__ == '__main__':
    unittest.main()