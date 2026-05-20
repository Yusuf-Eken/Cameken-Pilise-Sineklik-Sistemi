MAIN_STYLE = """
QMainWindow { 
    background-color: #0A0A0A; 
}

#Sidebar { 
    background-color: #111111; 
    border-right: 1px solid #222;
}

QLabel { 
    color: #E0E0E0; 
    font-family: 'Segoe UI', sans-serif;
    font-size: 13px;
}

QGroupBox { 
    color: #A52A2A; 
    font-weight: bold; 
    border: 1px solid #333; 
    border-radius: 10px; 
    margin-top: 15px; 
    padding-top: 15px; 
}

QGroupBox QLabel {
    color: #FFFFFF;
}

/* GİRİŞ ALANLARI */
QLineEdit, QComboBox, QSpinBox { 
    background: #1A1A1A; 
    border: 1px solid #444; 
    border-radius: 5px; 
    color: #FFFFFF; 
    padding: 8px; 
}

QLineEdit:focus, QComboBox:focus { 
    border: 1px solid #A52A2A; 
}

/* QCOMBOBOX AÇILIR LİSTE HATASI ÇÖZÜMÜ */
QComboBox QAbstractItemView {
    background-color: #1A1A1A;
    color: #FFFFFF;
    selection-background-color: #A52A2A;
    selection-color: #FFFFFF;
    border: 1px solid #444;
    outline: none;
}

#NavBtn { 
    background: transparent; 
    color: #888; 
    border: none; 
    padding: 15px; 
    text-align: left; 
    font-size: 14px; 
    font-weight: bold;
}

#NavBtn:hover { 
    background: #1A1A1A; 
    color: white; 
}

#NavBtn:checked { 
    background: #A52A2A; 
    color: white; 
    border-radius: 5px; 
}

QTableWidget { 
    background: #111; 
    color: white; 
    gridline-color: #222; 
    border: 1px solid #333;
}

QHeaderView::section {
    background-color: #222;
    color: #AAA;
    padding: 5px;
    border: 1px solid #333;
}

#ActionBtn { 
    background: #A52A2A; 
    color: white; 
    border-radius: 8px; 
    padding: 10px; 
    font-weight: bold; 
}

QCheckBox { 
    color: white; 
    font-weight: bold; 
}

ModernResultCard {
    background-color: #161616;
    border: 1px solid #252525;
    border-radius: 12px;
}
""" 