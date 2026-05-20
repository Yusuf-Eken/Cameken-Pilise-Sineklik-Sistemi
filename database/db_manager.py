import sqlite3
import json
import os

class DBManager:
    def __init__(self):
        # --- PROFESYONEL VERİ YOLU AYARI ---
        # Kullanıcının bilgisayarındaki 'AppData/Local' klasörünü bulur
        app_data_dir = os.path.join(os.environ['LOCALAPPDATA'], "Cameken")
        
        # Eğer Cameken klasörü yoksa (ilk kurulumda) oluşturur
        if not os.path.exists(app_data_dir):
            os.makedirs(app_data_dir)
            
        # Veritabanı dosyasının tam yolunu belirler
        # Örn: C:\Users\Kullanici\AppData\Local\Cameken\cameken_data.db
        db_path = os.path.join(app_data_dir, "cameken_data.db")
        
        # Veritabanına bu güvenli yoldan bağlanır
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS archives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT,
            date TEXT,
            basket_json TEXT
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def save_to_archive(self, customer, date, basket):
        query = "INSERT INTO archives (customer, date, basket_json) VALUES (?, ?, ?)"
        self.conn.execute(query, (customer, date, json.dumps(basket)))
        self.conn.commit()

    def get_all_archives(self):
        return self.conn.execute("SELECT id, customer, date, basket_json FROM archives ORDER BY id DESC").fetchall()