from PyQt5 import QtCore, QtGui, QtWidgets
class FormTransp(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.FormTransp()

    def FormTransp(self):
        self.setStyleSheet("""QWidget { background-color: #DCE8DF;}""")

# إنشاء QTabWidget الرئيسي
        self.tabs = QtWidgets.QTabWidget(self)

# إنشاء الصفحتين
        self.tab1 = QtWidgets.QWidget()
        self.tab2 = QtWidgets.QWidget()

# محتوى الصفحة الأولى
        self.layout1 = QtWidgets.QVBoxLayout(self.tab1)
        self.label1 = QtWidgets.QLabel("Contenu Transporteurs")
        self.layout1.addWidget(self.label1)

# محتوى الصفحة الثانية
        self.layout2 = QtWidgets.QVBoxLayout(self.tab2)
        self.label2 = QtWidgets.QLabel("Contenu Transporteurs2")
        self.layout2.addWidget(self.label2)

# إضافة الصفحتين إلى QTabWidget
        self.tabs.addTab(self.tab1, "Transporteurs")
        self.tabs.addTab(self.tab2, "Transporteurs2")

# التخطيط الرئيسي
        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.main_layout.addWidget(self.tabs)
        self.btn_layout = QtWidgets.QHBoxLayout()

        self.btn_add = QtWidgets.QPushButton("Ajouter un nouveau transporteur")
        self.btn_add.setObjectName("simple_btn")
        self.btn_add.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.main_layout.addWidget(self.btn_add)
        self.btn_add.setToolTip("  Ajouter un nouveau transporteur")
        self.btn_add.setIcon(QtGui.QIcon("icons/add.png"))
        self.btn_add.setIconSize(QtCore.QSize(30, 30))
