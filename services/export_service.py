import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from core.calculator import resource_path

# --- TÜRKÇE FONT KAYDI VE AYARI ---
FONT_REG = "Arial-Turkish"
FONT_BOLD = "Arial-Turkish-Bold"
try:
    # Windows sistemindeki Arial fontlarını kullanarak Türkçe karakter desteği sağlarız
    pdfmetrics.registerFont(TTFont(FONT_REG, "C:\\Windows\\Fonts\\arial.ttf"))
    pdfmetrics.registerFont(TTFont(FONT_BOLD, "C:\\Windows\\Fonts\\arialbd.ttf"))
except:
    # Fontlar bulunamazsa standart fontlara döner (Karakter sorunu oluşabilir)
    FONT_REG = "Helvetica"
    FONT_BOLD = "Helvetica-Bold"

class ExportService:
    @staticmethod
    def generate_pdf(customer, date, basket):
        # PDF KAYIT YOLU AYARI (Kullanıcın Belgelerim Klasörü)
        documents_path = os.path.join(os.path.expanduser("~"), "Documents", "Cameken_Uretim_Formlari")
        
        # Klasör yoksa oluştur, yetki hatası olursa Masaüstüne yönlendir
        if not os.path.exists(documents_path):
            try:
                os.makedirs(documents_path)
            except:
                documents_path = os.path.join(os.path.expanduser("~"), "Desktop")

        # Dosya adını güvenli hale getir
        safe_name = "".join([c for c in (customer or "Genel") if c.isalnum() or c in (' ')])
        timestamp = datetime.now().strftime('%H%M%S')
        file_name = f"Uretim_Formu_{safe_name.replace(' ', '_')}_{timestamp}.pdf"
        
        full_path = os.path.join(documents_path, file_name)
        
        c = canvas.Canvas(full_path, pagesize=A4)
        w, h = A4

        # --- 1. KURUMSAL HEADER (LOGO SOL ÜST - BAŞLIKLAR SAĞ ÜST) ---
        logo_path = resource_path("assets/logo.jpg")
        if os.path.exists(logo_path):
            try: 
                c.drawImage(logo_path, 40, h - 95, width=110, preserveAspectRatio=True)
            except: 
                pass
        
        c.setFont(FONT_BOLD, 20)
        c.setFillColor(colors.HexColor("#A52A2A"))
        c.drawRightString(w - 40, h - 55, "CAMEKEN YAPI SİSTEMLERİ")
        
        c.setFont(FONT_REG, 13)
        c.setFillColor(colors.HexColor("#333333"))
        c.drawRightString(w - 40, h - 75, "PİLİSE SİNEKLİK ÜRETİM VE KESİM TALİMAT FORMU")

        # Kurumsal Kırmızı Çizgi
        c.setStrokeColor(colors.HexColor("#A52A2A"))
        c.setLineWidth(2)
        c.line(40, h - 105, w - 40, h - 105)

        # --- 2. MÜŞTERİ VE TARİH BİLGİLERİ ---
        c.setFont(FONT_BOLD, 10)
        c.setFillColor(colors.black)
        c.drawString(40, h - 125, f"MÜŞTERİ / FİRMA: {customer.upper() if customer else 'GENEL SİPARİŞ'}")
        c.drawRightString(w - 40, h - 125, f"TARİH: {date if date else datetime.now().strftime('%d.%m.%Y')}")

        # --- 3. ÜRETİM VE KESİM TABLOSU ---
        # Sütun başlıkları (Kısaltmalar tamamen kaldırıldı)
        table_data = [["SİSTEM TİPİ", "ADET", "DIŞ ÖLÇÜ", "TÜL BOYU / TEPE", "İP BOYU", "YATAY PROFİL", "DİKEY PROFİL", "KANAT PROFİLİ", "TUTAR"]]
        
        grand_total = 0.0
        for item in basket:
            grand_total += item['toplam_fiyat']
            row = [
                f"{item['tip']} {'(R)' if item.get('renkli') else ''}",
                str(item['adet']),
                f"{item['en']}x{item['boy']}",
                f"{item['tul_boyu']} cm\n({item['tül_tepe_adedi']} Tepe)",
                f"{item['ip_boyu']} cm\n({item['ip_adet']} Adet)",
                f"{item['yatay_profil']} cm",
                f"{item['dikey_profil']} cm",
                f"{item['kanat_profil']} cm",
                f"{item['toplam_fiyat']} TL"
            ]
            table_data.append(row)

        # Tablo tasarımı ve sütun genişlikleri (A4 genişliğine sığacak şekilde ayarlandı)
        table = Table(table_data, colWidths=[70, 30, 65, 65, 65, 65, 65, 65, 60])
        style = TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#A52A2A")), # Başlık arka planı
            ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),           # Başlık yazı rengi
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),                       # Tüm tabloyu ortala
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),                     # Hücre içi dikey ortalama
            ('FONTNAME', (0,0), (-1,-1), FONT_REG),                    # Türkçe font kullanımı
            ('FONTSIZE', (0,0), (-1,0), 7.5),                          # Başlık yazı boyutu
            ('FONTSIZE', (0,1), (-1,-1), 7),
            ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.whitesmoke, colors.white]),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 8),
        ])
        table.setStyle(style)
        
        table.wrapOn(c, w, h)
        table_height = len(table_data) * 42
        table.drawOn(c, 40, h - 165 - table_height)

        c.setFont(FONT_BOLD, 11)
        c.drawRightString(w - 40, h - 180 - table_height, f"GENEL TOPLAM: {grand_total:.2f} TL")

        c.setFont(FONT_REG, 8)
        c.setFillColor(colors.grey)
        c.drawString(40, 30, "Bu belge Cameken Yapı Sistemleri Otomasyonu tarafından oluşturulmuştur.")
        
        c.save()
        
        try:
            os.startfile(full_path)
        except:
            pass