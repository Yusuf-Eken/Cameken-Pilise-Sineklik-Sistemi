# Cameken Pilise Sineklik Ölçü Hesaplama ve Üretim Sistemi

Bu uygulama, **Cameken Yapı Sistemleri** için geliştirilmiş, profesyonel bir üretim otomasyonu ve sipariş yönetim yazılımıdır. 

## 🚀 Temel Özellikler
- **Hatasız Hesaplama:** Sabit eksiltme mantığıyla milimetrik kesim ölçüleri.
- **Akıllı Fiyatlandırma:** Ölçü bazlı otomatik fiyatlandırma ve renk farkı hesaplama.
- **Sepet Sistemi:** Tek siparişte birden fazla ürün yönetimi.
- **Kurumsal Raporlama:** Otomatik oluşturulan logolu ve antetli PDF üretim formları.
- **Güvenli Arşiv:** Yapılan tüm siparişlerin yerel veritabanında saklanması ve geçmişe dönük erişim.

## 🛠 Kullanılan Teknolojiler
- **Dil:** Python 3.12
- **Arayüz:** PySide6 (Qt for Python)
- **PDF Motoru:** ReportLab & Pillow
- **Veritabanı:** SQLite3
- **Paketleme:** PyInstaller & Inno Setup

## 📦 Kurulum
1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt

2. Uygulamayı çalıştırın:
   python main.py
   