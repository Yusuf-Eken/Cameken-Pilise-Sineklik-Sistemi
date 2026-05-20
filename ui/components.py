from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout

class ModernResultCard(QFrame):
    def __init__(self, title):
        super().__init__()
        self.setObjectName("ResultCard")
        self.setMinimumHeight(100)
        
        layout = QVBoxLayout(self)
        self.title_label = QLabel(title.upper())
        self.title_label.setStyleSheet("color: #888; font-size: 10px; font-weight: 800;")
        
        val_layout = QHBoxLayout()
        self.value_label = QLabel("0.00")
        self.value_label.setStyleSheet("color: #FFF; font-size: 24px; font-weight: bold;")
        
        self.unit_label = QLabel("cm")
        self.unit_label.setStyleSheet("color: #A52A2A; font-weight: bold; font-size: 12px;")
        
        val_layout.addWidget(self.value_label)
        val_layout.addWidget(self.unit_label)
        val_layout.addStretch()
        
        layout.addWidget(self.title_label)
        layout.addLayout(val_layout)

    def update_data(self, value, unit_text="cm"):
        self.value_label.setText(str(value))
        self.unit_label.setText(unit_text)