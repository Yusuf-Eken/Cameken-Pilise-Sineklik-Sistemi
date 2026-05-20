import re
import sys
import os
import math

def resource_path(relative_path):
    """ PyInstaller paketlemesi için dosya yollarını dinamik olarak yönetir """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def safe_float(value):
    """ Kullanıcı girişlerini çökme korumalı sayıya (float) çevirir """
    if value is None: 
        return 0.0
    value = str(value).strip().replace(",", ".")
    value = re.sub(r"[^0-9.]", "", value)
    parts = value.split(".")
    if len(parts) > 2: 
        value = parts[0] + "." + "".join(parts[1:])
    if value == "" or value == ".": 
        return 0.0
    try: 
        return float(value)
    except: 
        return 0.0

class CalcService:
    @staticmethod
    def calculate(sys_type, en_raw, boy_raw, adet_raw, is_renkli):
        en = safe_float(en_raw)
        boy = safe_float(boy_raw)
        adet = int(adet_raw)
        
        # --- ÜRETİM FORMÜLLERİ ---
        # Tül Tepe Adedi = (En / 2) + 2
        tepe_adedi = (en / 2) + 2 if en > 0 else 0
        # İp Boyu = Boy x 3.5
        ip_boyu_toplam = boy * 3.5
        
        # --- FİYAT HESAPLAMA ALGORİTMASI ---
        # Ölçüleri en yakın üst 10'luk kata yuvarla (Örn: 63 -> 70)
        en_yuvarlanmis = math.ceil(en / 10) * 10
        boy_yuvarlanmis = math.ceil(boy / 10) * 10
        
        fiyat = 0.0
        
        # 1. KAPI DUBLE GRUBU
        if sys_type == "Kapı Duble":
            base_en, base_boy, base_fiyat = 80, 210, 2200
            en_fark = max(0, en_yuvarlanmis - base_en)
            boy_fark = max(0, boy_yuvarlanmis - base_boy)
            fiyat = base_fiyat + (en_fark / 10 * 100) + (boy_fark / 10 * 100)
            
        # 2. KAPI TEKLİ GRUBU
        elif sys_type == "Kapı Tekli":
            base_en, base_boy, base_fiyat = 80, 210, 1100
            en_fark = max(0, en_yuvarlanmis - base_en)
            boy_fark = max(0, boy_yuvarlanmis - base_boy)
            fiyat = base_fiyat + (en_fark / 10 * 50) + (boy_fark / 10 * 50)

        # 3. PENCERE DUBLE GRUBU (İnce Duble dahil)
        elif sys_type in ["Pencere Duble", "İnce Duble"]:
            base_en, base_boy, base_fiyat = 60, 120, 1600
            en_fark = max(0, en_yuvarlanmis - base_en)
            boy_fark = max(0, boy_yuvarlanmis - base_boy)
            fiyat = base_fiyat + (en_fark / 10 * 100) + (boy_fark / 10 * 100)
            
        # 4. PENCERE TEKLİ GRUBU (Dikey, Yatay, İnce Dikey, İnce Yatay)
        else:
            base_en, base_boy, base_fiyat = 60, 120, 800
            en_fark = max(0, en_yuvarlanmis - base_en)
            boy_fark = max(0, boy_yuvarlanmis - base_boy)
            fiyat = base_fiyat + (en_fark / 10 * 50) + (boy_fark / 10 * 50)

        # Renk farkı ilavesi
        if is_renkli: 
            fiyat += 30
        
        toplam_fiyat = fiyat * adet

        # --- KESİM ÖLÇÜLERİ (SABİT EKSİLTME) ---
        res = {}
        if "Dikey" in sys_type or "Kapı Tekli" in sys_type:
            res = {"tul_boyu": en - 4.5, "yatay_profil": en - 7.8, "dikey_profil": boy - 3.5, "kanat_profil": en - 8.5, "kanat_adet": 1, "ip_adet": 2}
        elif "Yatay" in sys_type:
            res = {"tul_boyu": boy - 4.5, "yatay_profil": en - 4.0, "dikey_profil": boy - 7.8, "kanat_profil": boy - 8.5, "kanat_adet": 1, "ip_adet": 2}
        elif "Duble" in sys_type:
            res = {"tul_boyu": boy - 4.5, "yatay_profil": en - 4.0, "dikey_profil": boy - 7.8, "kanat_profil": boy - 8.5, "kanat_adet": 2, "ip_adet": 4}

        res.update({
            "tül_tepe_adedi": tepe_adedi, 
            "ip_boyu": ip_boyu_toplam, 
            "en": en, 
            "boy": boy, 
            "tip": sys_type, 
            "birim_fiyat": fiyat, 
            "toplam_fiyat": toplam_fiyat, 
            "renkli": is_renkli,
            "adet": adet
        })
        return res