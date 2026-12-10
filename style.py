def use_style(app):
    app.setStyleSheet("""
QWidget {
    background-color: #E4E8F2;
    font-family: 'Sakkal Majalla';
    }
            

QGroupBox {
    background-color: #DCE8DF;
    border: 1px solid 080200;
    border-radius: 10px;
    margin-top: 15px;
    padding: 10px;
    font-size: 22px;
    font-weight: bold;
    }
QPushButton#btn_menu {
    background-color: #DCE8DF;
    color: #374151;
    border-radius: 8px;
    padding: 5px 14px;
    font-family: 'Sakkal Majalla';
    font-size: 34px;
    font-weight: bold;
}

QPushButton#btn_menu:hover {
    background-color: #C5D8CA;
}

QPushButton#btn_menu:checked {
    background-color: #DCE8DF;
    color: red;
    font-weight: bold;
}
QWidget#transp_page {background-color: #DCE8DF;}
QPushButton#simple_btn {
    background-color: #6B4F3A;
    color: white;
    border: 2px solid #6B4F3A;
    border-radius: 8px;
    padding: 8px;
    font-family: 'Sakkal Majalla';
    font-size: 38px;
    font-weight: bold;
}

QPushButton#simple_btn:hover {
    background-color: #8B6B50;
    color: white;
}

QPushButton#simple_btn:pressed {
    background-color: #16213E;
    color: white;
}
QComboBox {
    background-color: white;
    color: #2C3E50;
    border: 1px solid #B8C2CC;
    border-radius: 8px;
    padding: 6px 10px;
    min-height: 35px;
    font-family: "Sakkal Majalla";
    font-size: 32px;
    }

QComboBox:hover {
    border: 1px solid #3498DB;
    }

QComboBox:focus {
    border: 1px solid #2980B9;
    }

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 30px;
    border-left: 1px solid #D5DDE5;
    border-top-right-radius: 8px;
    border-bottom-right-radius: 8px;
    }

QComboBox QAbstractItemView {
    background-color: white;
    color: #2C3E50;
    selection-background-color: #D6EAF8;
    selection-color: #154360;
    border: 1px solid #B8C2CC;
    outline: 0;
    }
QLabel {
    background-color: transparent;
    color: #333333;
    font-family: "Sakkal Majalla";
    font-size: 45px;
    font-weight: bold;
    padding: 2px;
    }
QLineEdit {
    background-color: white;
    border: 1px solid #B8C2CC;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 30px;
    color: #333333;
    }
    QLineEdit:focus {
    border: 2px solid #3E6DEC;
    }
    QLineEdit:hover {
    border: 1px solid #3E6DEC;
    }
    QLineEdit::placeholder {
    color: #999999;
    }
            QTableWidget {
    background-color: #e0e0d1;
    gridline-color: #999;
    font-size: 30px;
    font-family: 'Sakkal Majalla';
    border: 2px solid #d1d9e6;
    border-radius: 10px;
}

QTableWidget::item {
    padding: 6px;
}

QTableWidget::item:selected {
    background-color: #1e90ff;
    color: white;
}

QTableView {
    background-color: #e0e0d1;
}

QTableView::item {
    padding: 6px;
}

QHeaderView::section {
    background-color: #E6FFE6;
    color: black;
    font-size: 28px;
    font-weight: bold;
    padding: 6px;
    border: none;
    border-right: 2px solid #999999;   /* خط فاصل عمودي */
    border-bottom: 2px solid #999999;  /* خط فاصل أفقي */
}

QTabWidget::pane {
    border: 1px solid #D0D7DE;
    border-radius: 6px;
    background: white;
}

QTabBar::tab {
   background: #E8EDF3;
    color: #333333;
    min-width: 180px;
    min-height: 45px;
    padding: 8px 20px;
    margin-right: 3px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    font-size: 20px;
    font-weight: bold;
}

QTabBar::tab:selected {
    background: #1976D2;
    color: white;
}

QTabBar::tab:hover:!selected {
    background: #BBDEFB;
    color: #1565C0;
}
""")
    