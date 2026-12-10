from PyQt5 import QtCore, QtGui, QtWidgets
class FormTransp(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.FormTransp()

    def FormTransp(self):
        self.tabs = QtWidgets.QTabWidget(self)
        self.tab1 = QtWidgets.QWidget()
        self.tab2 = QtWidgets.QWidget()

        self.layout1 = QtWidgets.QGridLayout(self.tab1)

        self.layout2 = QtWidgets.QGridLayout(self.tab2)
        self.label2 = QtWidgets.QLabel("Contenu Transporteurs2")
        self.layout2.addWidget(self.label2, 0, 0, alignment=QtCore.Qt.AlignCenter)

        self.tabs.addTab(self.tab1, "Transporteurs")
        self.tabs.addTab(self.tab2, "Transporteurs2")

        self.main_layout = QtWidgets.QVBoxLayout(self)
        self.main_layout.addWidget(self.tabs)
        self.btn_layout = QtWidgets.QHBoxLayout()




        self.label_prenom_ar = QtWidgets.QLabel("الإسم:")
        self.layout1.addWidget(self.label_prenom_ar, 0, 0)
        self.lable_nom_ar = QtWidgets.QLabel("اللقب:")
        self.layout1.addWidget(self.lable_nom_ar, 0, 1)
        self.label_prenom_fr = QtWidgets.QLabel("Prénom:")
        self.layout1.addWidget(self.label_prenom_fr, 0, 2)
        self.label_nom_fr = QtWidgets.QLabel("Nom:")   
        self.layout1.addWidget(self.label_nom_fr, 0, 3)



        # المسافات والهوامش
        self.layout1.setSpacing(12)
        self.layout1.setContentsMargins(15, 20, 15, 20)

        # تمديد الأعمدة
        self.layout1.setColumnStretch(1, 1)
        self.layout1.setColumnStretch(3, 1)

        # الصفحة الثانية
        self.layout2 = QtWidgets.QVBoxLayout(self.tab2)
        self.label2 = QtWidgets.QLabel("Contenu Transporteurs2")
        self.layout2.addWidget(self.label2)

        self.btn_add = QtWidgets.QPushButton("Ajouter un nouveau transporteur| إظافة ناقل جديد")
        self.btn_add.setObjectName("simple_btn")
        self.btn_add.setCheckable(False)
        self.btn_add.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.main_layout.addWidget(self.btn_add)
        self.btn_add.setToolTip("  Ajouter un nouveau transporteur")
        self.btn_add.setIcon(QtGui.QIcon("icons/add.png"))
        self.btn_add.setIconSize(QtCore.QSize(30, 30))
        self.main_layout.addWidget(self.btn_add)



