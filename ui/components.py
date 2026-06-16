from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout
from PySide6.QtCore import Qt

class ModernResultCard(QFrame):
    def __init__(self, title):
        super().__init__()
        self.setObjectName("ResultCard")
        self.setMinimumHeight(115)
        self.setStyleSheet("background-color: #161616; border: 1px solid #252525; border-radius: 12px;")
        
        layout = QVBoxLayout(self)
        
        self.title_label = QLabel(title.upper())
        self.title_label.setStyleSheet("color: #888; font-size: 10px; font-weight: 800; border: none;")
        
        val_layout = QHBoxLayout()
        self.value_label = QLabel("0.00")
        self.value_label.setStyleSheet("color: #FFF; font-size: 24px; font-weight: bold; border: none;")
        
        self.unit_label = QLabel("cm")
        self.unit_label.setStyleSheet("color: #A52A2A; font-weight: bold; font-size: 12px; border: none;")
        
        val_layout.addWidget(self.value_label); val_layout.addWidget(self.unit_label); val_layout.addStretch()
        
        # ALT BİLGİ / UYARI ETİKETİ
        self.info_label = QLabel("")
        self.info_label.setStyleSheet("color: #666; font-size: 9px; font-style: italic; border: none;")
        self.info_label.setWordWrap(True)
        
        layout.addWidget(self.title_label)
        layout.addLayout(val_layout)
        layout.addWidget(self.info_label)

    def update_data(self, value, unit_text="cm", info_text=""):
        self.value_label.setText(str(value))
        self.unit_label.setText(unit_text)
        self.info_label.setText(info_text)