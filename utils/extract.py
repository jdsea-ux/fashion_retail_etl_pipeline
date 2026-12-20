import time
import requests
from bs4 import BeautifulSoup

def scrape_fashion_data(base_url):
    all_products = []
    page = 1
    
    while page <= 50:
        #Karena halaman 1 memiliki url berbeda dengan halaman selanjutnya
        if page == 1:
            url = base_url
        else:
            url = f"{base_url}/page{page}"
            
        print(f"Scraping halaman: {url}")
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status() 
            
            soup     = BeautifulSoup(response.text, 'html.parser')
            products = soup.find_all('div', class_='collection-card') 
            
            if not products:
                print("Tidak ada produk lagi yang ditemukan.")
                break
                
            for product in products:
                #Mengambil nama produk
                name_tag = product.find('h3', class_='product-title')
                title = name_tag.text.strip() if name_tag else "N/A"
                
                #Mengambil harga produk
                price_tag = product.find('span', class_='price')
                price = price_tag.text.strip() if price_tag else "N/A"
                
                #Menangkap atribut lainnya
                colors = "N/A"
                rating = "N/A"
                size   = "N/A"
                gender = "N/A"
                
                info_tags = product.find_all(['p', 'span', 'div'])
                for tag in info_tags:
                    text = tag.text.strip()
                    # Pakai batasan panjang karakter agar judul baju tidak salah tangkap
                    if 'Colors' in text and len(text) < 20:
                        colors = text
                    elif ('/' in text or 'Rating' in text) and len(text) < 30:
                        rating = text
                    elif 'Size' in text and len(text) < 20:
                        size = text
                    elif 'Gender' in text and len(text) < 20:
                        gender = text

                #Menyimpan hasil tangkapan 
                all_products.append({
                    'Title': title,
                    'Price': price,
                    'Rating': rating,
                    'Colors': colors,
                    'Size': size,
                    'Gender': gender
                })
            
            page += 1
            time.sleep(1) #Jeda 1 detik
            
        except requests.exceptions.RequestException as e:
            print(f"Terjadi error koneksi di halaman {page}: {e}")
            break
        except Exception as e:
            print(f"Terjadi error tidak terduga di halaman {page}: {e}")
            break
            
    return all_products