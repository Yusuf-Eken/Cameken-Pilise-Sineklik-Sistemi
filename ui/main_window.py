import os
import json
from datetime import datetime
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.calculator import CalcService, safe_float, resource_path
from services.export_service import ExportService
from database.db_manager import DBManager
from .components import ModernResultCard
from .styles import MAIN_STYLE

class SplashScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(700, 500)
        screen = QGuiApplication.primaryScreen().availableGeometry()
        self.move((screen.width() - self.width()) // 2, (screen.height() - self.height()) // 2)
        self.setWindowFlags(Qt.Window | Qt.CustomizeWindowHint | Qt.WindowTitleHint)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        logo_lbl = QLabel()
        logo_file = resource_path("assets/logo.jpg")
        if os.path.exists(logo_file):
            logo_lbl.setPixmap(QPixmap(logo_file).scaled(350, 350, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        layout.addWidget(logo_lbl, alignment=Qt.AlignCenter)

        title = QLabel("CAMEKEN YAPI SİSTEMLERİ")
        title.setStyleSheet("font-size: 24px; font-weight: 900; color: #A52A2A; margin-top: 15px;")
        layout.addWidget(title, alignment=Qt.AlignCenter)

        sub = QLabel("Pilise Sineklik Ölçü Hesaplama Sistemi")
        sub.setStyleSheet("font-size: 14px; color: #555;")
        layout.addWidget(sub, alignment=Qt.AlignCenter)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = DBManager()
        self.setWindowTitle("CAMEKEN YAPI SİSTEMLERİ | Üretim Terminali")

        icon_path = resource_path("assets/icon.ico")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        self.setStyleSheet(MAIN_STYLE)
        self.basket = []
        self.setup_ui()

    def keyPressEvent(self, event):
        """ F11 ile Tam Ekran / ESC ile Görev Çubuğu Görünür Maximized Mod """
        if event.key() == Qt.Key_F11:
            if self.isFullScreen():
                self.showMaximized()
            else:
                self.showFullScreen()
        elif event.key() == Qt.Key_Escape:
            self.showMaximized()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_lay = QHBoxLayout(central)
        main_lay.setContentsMargins(0, 0, 0, 0)
        main_lay.setSpacing(0)

        # SIDEBAR (SOL MENÜ)
        sidebar = QWidget()
        sidebar.setFixedWidth(260)
        sidebar.setObjectName("Sidebar")

        side_lay = QVBoxLayout(sidebar)
        side_lay.setContentsMargins(20, 40, 20, 20)

        logo = QLabel()
        logo_file = resource_path("assets/logo.jpg")
        if os.path.exists(logo_file):
            logo.setPixmap(QPixmap(logo_file).scaled(130, 130, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        side_lay.addWidget(logo, alignment=Qt.AlignCenter)
        side_lay.addSpacing(30)

        self.btn_nav_calc = QPushButton("📊 SİPARİŞ OLUŞTUR")
        self.btn_nav_calc.setObjectName("NavBtn")
        self.btn_nav_calc.setCheckable(True)
        self.btn_nav_calc.setChecked(True)

        self.btn_nav_arch = QPushButton("📜 SİPARİŞ ARŞİVİ")
        self.btn_nav_arch.setObjectName("NavBtn")
        self.btn_nav_arch.setCheckable(True)

        side_lay.addWidget(self.btn_nav_calc)
        side_lay.addWidget(self.btn_nav_arch)
        side_lay.addStretch()

        main_lay.addWidget(sidebar)

        # PAGES
        self.pages = QStackedWidget()
        self.pages.addWidget(self.init_calc_page())
        self.pages.addWidget(self.init_archive_page())
        main_lay.addWidget(self.pages)

        self.btn_nav_calc.clicked.connect(lambda: self.pages.setCurrentIndex(0))
        self.btn_nav_arch.clicked.connect(self.load_archive)

    def init_calc_page(self):
        page = QWidget()
        lay = QVBoxLayout(page)
        lay.setContentsMargins(30, 30, 30, 30)

        # 1. BÖLÜM: MÜŞTERİ BİLGİLERİ
        info_grp = QGroupBox("MÜŞTERİ BİLGİLERİ")
        info_lay = QHBoxLayout(info_grp)

        self.in_cust = QLineEdit()
        self.in_cust.setPlaceholderText("Müşteri Adı")

        self.in_date = QLineEdit()
        self.in_date.setText(datetime.now().strftime("%d.%m.%Y"))

        info_lay.addWidget(QLabel("Müşteri:"))
        info_lay.addWidget(self.in_cust)
        info_lay.addWidget(QLabel("Tarih:"))
        info_lay.addWidget(self.in_date)

        lay.addWidget(info_grp)

        content = QHBoxLayout()
        left = QVBoxLayout()

        # 2. BÖLÜM: TEKNİK HESAPLAMA (Girişler ve Ölçü Kartları)
        calc_grp = QGroupBox("TEKNİK HESAPLAMA")
        calc_lay = QVBoxLayout(calc_grp)

        grid_in = QGridLayout()
        self.cb_type = QComboBox()
        self.cb_type.addItems([
            "Dikey", "Yatay", "Pencere Duble", "Kapı Tekli",
            "Kapı Duble", "İnce Dikey", "İnce Yatay", "İnce Duble"
        ])

        self.in_en = QLineEdit(); self.in_en.setPlaceholderText("En (cm)")
        self.in_boy = QLineEdit(); self.in_boy.setPlaceholderText("Boy (cm)")
        self.in_adet = QSpinBox(); self.in_adet.setRange(1, 999)
        self.chk_renk = QCheckBox("Renkli Profil (+30 TL)")

        grid_in.addWidget(QLabel("Sistem:"), 0, 0)
        grid_in.addWidget(self.cb_type, 0, 1)
        grid_in.addWidget(QLabel("Ölçü (En x Boy):"), 1, 0)
        grid_in.addWidget(self.in_en, 1, 1)
        grid_in.addWidget(self.in_boy, 1, 2)
        grid_in.addWidget(QLabel("Adet / Renk:"), 2, 0)
        grid_in.addWidget(self.in_adet, 2, 1)
        grid_in.addWidget(self.chk_renk, 2, 2)

        calc_lay.addLayout(grid_in)

        # Teknik Ölçü Kartları
        self.card_tepe = ModernResultCard("Tül Tepe Adedi")
        self.cards = {k: ModernResultCard(k.replace("_", " ")) for k in
                      ["tul_boyu", "ip_boyu", "yatay_profil", "dikey_profil", "kanat_profil"]}

        card_grid = QGridLayout()
        card_grid.addWidget(self.card_tepe, 0, 0)
        for i, (k, c) in enumerate(self.cards.items()):
            card_grid.addWidget(c, (i + 1) // 3, (i + 1) % 3)

        calc_lay.addLayout(card_grid)
        left.addWidget(calc_grp)

        # 3. BÖLÜM: FİYAT ÖZETİ (ÖLÇÜLERİN DIŞINDA, AYRI BİR GRUP)
        price_grp = QGroupBox("FİYAT ÖZETİ")
        price_lay = QHBoxLayout(price_grp)

        self.card_price = ModernResultCard("Birim Fiyat")
        self.card_total = ModernResultCard("Satır Toplamı")
        self.card_total.setStyleSheet("background-color: #1B5E20; border: 1px solid #FFF; border-radius: 12px;")

        price_lay.addWidget(self.card_price)
        price_lay.addWidget(self.card_total)

        left.addWidget(price_grp)

        # LİSTEYE EKLE BUTONU (Fiyat Özetinin Altında)
        self.btn_add = QPushButton("📥 LİSTEYE EKLE")
        self.btn_add.setObjectName("ActionBtn")
        self.btn_add.clicked.connect(self.add_to_basket)

        left.addWidget(self.btn_add)
        left.addStretch()

        # SAĞ PANEL: SİPARİŞ ÖZETİ TABLOSU
        right = QVBoxLayout()
        right.addWidget(QLabel("SİPARİŞ ÖZETİ"))

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Tip", "Ölçü", "Adet", "Tutar", "İşlem"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        right.addWidget(self.table)

        self.lbl_grand_total = QLabel("GENEL TOPLAM: 0.00 TL")
        self.lbl_grand_total.setStyleSheet("font-size: 18px; font-weight: bold; color: #1B5E20; background: white; padding: 10px; border-radius: 5px;")
        right.addWidget(self.lbl_grand_total)

        self.btn_finish = QPushButton("📄 SİPARİŞİ TAMAMLA VE PDF ÇIKART")
        self.btn_finish.setObjectName("ActionBtn")
        self.btn_finish.setStyleSheet("background:#1B5E20; height:50px;")
        self.btn_finish.clicked.connect(self.complete_order)

        right.addWidget(self.btn_finish)

        content.addLayout(left, 1)
        content.addLayout(right, 1)

        lay.addLayout(content)

        # Sinyal Bağlantıları
        self.in_en.textChanged.connect(self.live_calc)
        self.in_boy.textChanged.connect(self.live_calc)
        self.cb_type.currentIndexChanged.connect(self.live_calc)
        self.in_adet.valueChanged.connect(self.live_calc)
        self.chk_renk.stateChanged.connect(self.live_calc)

        self.live_calc()
        return page

    def init_archive_page(self):
        page = QWidget()
        lay = QVBoxLayout(page)
        lay.setContentsMargins(30, 30, 30, 30)

        lay.addWidget(QLabel("TAMAMLANMIŞ SİPARİŞ ARŞİVİ"))

        self.arch_table = QTableWidget()
        self.arch_table.setColumnCount(4)
        self.arch_table.setHorizontalHeaderLabels(["ID", "Müşteri / Firma", "Tarih", "İşlemler"])
        self.arch_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        lay.addWidget(self.arch_table)
        return page

    def live_calc(self):
        res = CalcService.calculate(
            self.cb_type.currentText(),
            self.in_en.text(),
            self.in_boy.text(),
            self.in_adet.value(),
            self.chk_renk.isChecked()
        )

        self.card_price.update_data(f"{res['birim_fiyat']}", "TL")
        self.card_total.update_data(f"{res['toplam_fiyat']}", "TL")
        self.card_tepe.update_data(f"{res['tül_tepe_adedi']}", "Adet")

        for k, card in self.cards.items():
            unit = "cm"
            warning = ""
            if k == "ip_boyu":
                unit = f"cm ({res['ip_adet']} Adet)"
                warning = "Formül kesinleşmedi - Gelecek güncellemede düzelecektir."
            
            card.update_data(res[k], unit, warning)

    def add_to_basket(self):
        if not self.in_en.text() or not self.in_boy.text():
            return

        res = CalcService.calculate(
            self.cb_type.currentText(),
            self.in_en.text(),
            self.in_boy.text(),
            self.in_adet.value(),
            self.chk_renk.isChecked()
        )

        self.basket.append(res)
        self.update_table()

        self.in_en.clear()
        self.in_boy.clear()
        self.in_adet.setValue(1)
        self.chk_renk.setChecked(False)

    def update_table(self):
        self.table.setRowCount(0)
        grand_total = 0.0

        for i, itm in enumerate(self.basket):
            grand_total += itm['toplam_fiyat']

            self.table.insertRow(i)
            self.table.setItem(i, 0, QTableWidgetItem(f"{itm['tip']} {'(R)' if itm['renkli'] else ''}"))
            self.table.setItem(i, 1, QTableWidgetItem(f"{itm['en']}x{itm['boy']}"))
            self.table.setItem(i, 2, QTableWidgetItem(str(itm['adet'])))
            self.table.setItem(i, 3, QTableWidgetItem(f"{itm['toplam_fiyat']} TL"))

            btn = QPushButton("Sil")
            btn.clicked.connect(lambda ch=None, idx=i: self.remove_item(idx))
            self.table.setCellWidget(i, 4, btn)

        self.lbl_grand_total.setText(f"GENEL TOPLAM: {grand_total:.2f} TL")

    def remove_item(self, idx):
        self.basket.pop(idx)
        self.update_table()

    def complete_order(self):
        if not self.basket:
            return

        c, d = self.in_cust.text(), self.in_date.text()

        self.db.save_to_archive(c, d, self.basket)
        ExportService.generate_pdf(c, d, self.basket)

        self.basket = []
        self.update_table()
        self.in_cust.clear()

    def load_archive(self):
        self.pages.setCurrentIndex(1)
        data = self.db.get_all_archives()

        self.arch_table.setRowCount(0)

        for i, r in enumerate(data):
            self.arch_table.insertRow(i)
            self.arch_table.setItem(i, 0, QTableWidgetItem(str(r[0])))
            self.arch_table.setItem(i, 1, QTableWidgetItem(r[1]))
            self.arch_table.setItem(i, 2, QTableWidgetItem(r[2]))

            btn = QPushButton("PDF Al")
            btn.clicked.connect(lambda ch=None, row=r: ExportService.generate_pdf(row[1], row[2], json.loads(row[3])))
            self.arch_table.setCellWidget(i, 3, btn)