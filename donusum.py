import pandas as pd
import sqlite3

# 1. CSV dosyasını oku (Ayırıcı olarak ';' belirtiyoruz)
csv_dosyasi = 'flags.csv'
df = pd.read_csv(csv_dosyasi, sep=';')

# 2. SQLite veritabanına bağlan (Dosya yoksa otomatik oluşturulur)
db_baglantisi = sqlite3.connect('bayraklar.db')

# 3. Veriyi tabloya aktar
# 'flags_table' tablonun adı olacak
df.to_sql('flags_table', db_baglantisi, if_exists='replace', index=False)

# Bağlantıyı kapat
db_baglantisi.close()

print("Veritabanı başarıyla oluşturuldu!")