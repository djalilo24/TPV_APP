from PyQt5 import QtCore, QtGui, QtWidgets
import mysql
from dateutil.relativedelta import relativedelta
class Transp(QtWidgets.QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.transp_ui()
    def transp_ui(self):
         
        self.group_transp  = QtWidgets.QVBoxLayout()
        self.add_transp = QtWidgets.QHBoxLayout()
        self.group_transp.addLayout(self.add_transp)
        self.group_search = QtWidgets.QHBoxLayout()
        self.group_search.setDirection(QtWidgets.QBoxLayout.RightToLeft)
        self.group_search.setContentsMargins(0, 40, 180, 0)
        self.group_transp.addLayout(self.group_search)
        self.group_table = QtWidgets.QVBoxLayout()
        self.group_table.setContentsMargins(0,40,0,0)
        self.group_transp.addLayout(self.group_table)
        #self.setObjectName("transp_page")
        #====================Bouton add transportor=========================
        self.add_transp_button = QtWidgets.QPushButton("Ajouter un nouveau transporteur| إظافة ناقل جديد")   
        self.add_transp_button.setIcon(QtGui.QIcon("icons/add.png"))
        self.add_transp_button.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.add_transp_button.setToolTip("  Ajouter un nouveau transporteur")
        self.add_transp_button.setIconSize(QtCore.QSize(28, 28))
        self.add_transp_button.setObjectName("simple_btn")
        #self.group_transp.addWidget(self.add_transp_button)        
        #self.add_transp_button.clicked.connect(self.form_fournisseur)
        self.group_transp.addSpacing(20)
        self.add_transp.addWidget(self.add_transp_button,alignment=QtCore.Qt.AlignHCenter)       
        self.setLayout(self.group_transp)
        self.add_transp_button.clicked.connect(self.call_form_transp)
        #===================comobox choix research===========================
        self.group_search.setSpacing(10)
        self.lable_search = QtWidgets.QLabel("البحث بواسطة",self)
        self.group_search.addWidget(self.lable_search,alignment=QtCore.Qt.AlignRight)
        #------------------------------
        self.search_transp = QtWidgets.QComboBox(self)
        self.search_transp.addItems(["","رقم القيد","اللقب","Nom"])
        self.search_transp.setMinimumWidth(200)
        self.search_transp.setSizePolicy(QtWidgets.QSizePolicy.Fixed,QtWidgets.QSizePolicy.Preferred) 
        self.search_transp.currentIndexChanged.connect(self.search_transp_changed)    
        self.group_search.addWidget(self.search_transp,alignment=QtCore.Qt.AlignRight)
        #-----------------------------
        self.lable_valua = QtWidgets.QLabel("قيمة البحث",self)
        self.group_search.addWidget(self.lable_valua,alignment=QtCore.Qt.AlignRight)
        #-----------------------------
        self.line_valua =QtWidgets.QLineEdit(self)
        self.line_valua.returnPressed.connect(self.search_button_clicked)
        self.group_search.addWidget(self.line_valua,alignment=QtCore.Qt.AlignRight)
        self.line_valua.setEnabled(False)
        self.line_valua.setPlaceholderText("إختر نوع البحث أولا")
        #-----------------------------
        self.btn_search = QtWidgets.QPushButton("   بـــحـــث   ")
        self.btn_search.setIcon(QtGui.QIcon("icons/search.png"))
        self.group_search.addWidget(self.btn_search,alignment=QtCore.Qt.AlignRight)
        self.btn_search.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.btn_search.setToolTip("  قثم بالبحث عن الناقلي")
        self.btn_search.setIconSize(QtCore.QSize(30, 30))
        self.btn_search.setObjectName("simple_btn")
        self.btn_search.clicked.connect(self.search_button_clicked) 
        #-----------------------------
        self.lable_rslt = QtWidgets.QLabel("نـــتــائـــــــــج البـــــحـــــــث",self)
        self.group_table.addWidget(self.lable_rslt,alignment=QtCore.Qt.AlignCenter)
        #-----------------------------        
        self.table_op = QtWidgets.QTableWidget(self)
        self.table_op.setColumnCount(6)
        self.table_op.setHorizontalHeaderLabels(["رقم القيد|#ID", "طبيعة المتعامل", "الإسم واللقب|الشركة", "رقم الهاتف", "تاريخ صلاحية المقرر", "تاريخ التوقف"])
        header = self.table_op.horizontalHeader()
        header.setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        header.setDefaultAlignment(QtCore.Qt.AlignCenter)
        self.group_table.addWidget(self.table_op)
        self.group_search.addStretch()
        self.group_transp.addStretch()

    #=============function choose=========================
    def search_button_clicked(self):
        self.table_op.setRowCount(0)  # delete all informations on table
        choix = self.search_transp.currentText()
        value = self.line_valua.text().strip()
        self.line_valua.clear()
   #=======================رقم القيد======================
        if choix == "رقم القيد":
            try:
              conn = mysql.connector.connect(
              host="localhost",
              user="root",
              password="guelma24@",
              database="DB_DTWGUELMA",
              connection_timeout=10,
              use_pure=True
              )
              SQL_SEARCH = conn.cursor()
              SQL_SEARCH.execute("SELECT NUM_QAID,TYPE_OP,concat(PRENOM_AR,' ',NOM_AR),TEL,DATE_MOQARAR,DATE_ARR_ACT,NOM_ENTREPRISE,ACTIVITE,TYPE_ENTREPRISE" \
                                 " FROM OPERATEUR WHERE NUM_QAID = %s", (value,))
              RESULT = SQL_SEARCH.fetchall()
              if RESULT:
                 for row_idx, row in enumerate(RESULT):
                    self.table_op.insertRow(row_idx)
                    row_color = None
                    if row[7] == 1:
                       row_color = QtGui.QColor(144, 238, 144)  # أخضر فاتح للنشط
                    elif row[7] == 0:
                         row_color = QtGui.QColor(255, 200, 200)  # أحمر فاتح للمتوقف
                    bool = False     
                    if row[1] == "شخص معنوي":  
                      bool=True 
                    for col_idx, value in enumerate(row):
                       item = QtWidgets.QTableWidgetItem(str(value))
                       item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                       font = QtGui.QFont("Sakkal Majalla", 24)
                       font.setBold(True)
                       item.setFont(font)
                       item.setTextAlignment(QtCore.Qt.AlignCenter)
                       if row_color:
                          item.setBackground(row_color)
                       if bool:
                          if col_idx == 2:
                             item.setText(row[8]+" "+row[6])  # عرض اسم الشركة بدلاً من الاسم واللقب
                       if col_idx == 4:
                          item.setText((row[4] + relativedelta(years=5)).strftime("%d/%m/%Y"))
                       self.table_op.setItem(row_idx, col_idx, item)
              else:
                 QtWidgets.QMessageBox.information(self, "نتائج البحث", "لا توجد نتائج مطابقة للبحث.")  
            except mysql.connector.Error as err:
               print("❌ خطأ أثناء الاتصال بقاعدة البيانات:", err)
            finally:
               if conn.is_connected():
                  SQL_SEARCH.close()
                  conn.close()
#♂=================================اللقب=========================
        elif choix == "اللقب":
            try:
              conn = mysql.connector.connect(
              host="localhost",
              user="root",
              password="guelma24@",
              database="DB_DTWGUELMA",
              connection_timeout=10,
              use_pure=True
              )
              SQL_SEARCH = conn.cursor()
              SQL_SEARCH.execute("SELECT NUM_QAID,TYPE_OP,concat(PRENOM_AR,' ',NOM_AR),TEL,DATE_MOQARAR,DATE_ARR_ACT,NOM_ENTREPRISE,ACTIVITE,TYPE_ENTREPRISE" \
                                 " FROM OPERATEUR WHERE NOM_AR = %s", (value,))
              RESULT = SQL_SEARCH.fetchall()
              if RESULT:
                 for row_idx, row in enumerate(RESULT):
                    self.table_op.insertRow(row_idx)
                    row_color = None
                    if row[7] == 1:
                       row_color = QtGui.QColor(144, 238, 144)  # أخضر فاتح للنشط
                    elif row[7] == 0:
                         row_color = QtGui.QColor(255, 200, 200)  # أحمر فاتح للمتوقف
                    bool = False
                    if row[1] == "شخص معنوي":  
                      bool=True 
                    for col_idx, value in enumerate(row):
                       item = QtWidgets.QTableWidgetItem(str(value))
                       item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                       font = QtGui.QFont("Sakkal Majalla", 24)
                       font.setBold(True)
                       item.setFont(font)
                       item.setTextAlignment(QtCore.Qt.AlignCenter)
                       if row_color:
                          item.setBackground(row_color)
                       if bool:
                          if col_idx == 2:
                             item.setText(row[8]+" "+row[6])  # عرض اسم الشركة بدلاً من الاسم واللقب
                       if col_idx == 4:
                          item.setText((row[4] + relativedelta(years=5)).strftime("%d/%m/%Y")) # إضافة الصفر في بداية رقم الهاتف
                       self.table_op.setItem(row_idx, col_idx, item)
              else:
                 QtWidgets.QMessageBox.information(self, "نتائج البحث", "لا توجد نتائج مطابقة للبحث.")  
            except mysql.connector.Error as err:
               print("❌ خطأ أثناء الاتصال بقاعدة البيانات:", err)
            finally:
               if conn.is_connected():
                  SQL_SEARCH.close()
                  conn.close()
#♂=================================NOM=========================
        elif choix == "Nom":
            try:
              conn = mysql.connector.connect(
              host="localhost",
              user="root",
              password="guelma24@",
              database="DB_DTWGUELMA",
              connection_timeout=10,
              use_pure=True
              )
              SQL_SEARCH = conn.cursor()
              SQL_SEARCH.execute("SELECT NUM_QAID,TYPE_OP,concat(PRENOM_AR,' ',NOM_AR),TEL,DATE_MOQARAR,DATE_ARR_ACT,NOM_ENTREPRISE,ACTIVITE,TYPE_ENTREPRISE" \
                                 " FROM OPERATEUR WHERE NOM = %s", (value,))
              RESULT = SQL_SEARCH.fetchall()
              if RESULT:
                 for row_idx, row in enumerate(RESULT):
                    self.table_op.insertRow(row_idx)
                    row_color = None
                    if row[7] == 1:
                       row_color = QtGui.QColor(144, 238, 144)  # أخضر فاتح للنشط
                    elif row[7] == 0:
                         row_color = QtGui.QColor(255, 200, 200)  # أحمر فاتح للمتوقف
                    bool = False
                    if row[1] == "شخص معنوي":  
                      bool=True 
                    for col_idx, value in enumerate(row):
                       item = QtWidgets.QTableWidgetItem(str(value))
                       item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                       font = QtGui.QFont("Sakkal Majalla", 24)
                       font.setBold(True)
                       item.setFont(font)
                       item.setTextAlignment(QtCore.Qt.AlignCenter)
                       if row_color:
                          item.setBackground(row_color)
                       if bool:
                          if col_idx == 2:
                             item.setText(row[8]+" "+row[6])  # عرض اسم الشركة بدلاً من الاسم واللقب
                       if col_idx == 4:
                          item.setText((row[4] + relativedelta(years=5)).strftime("%d/%m/%Y")) # إضافة الصفر في بداية رقم الهاتف
                       self.table_op.setItem(row_idx, col_idx, item)
              else:
                 QtWidgets.QMessageBox.information(self, "نتائج البحث", "لا توجد نتائج مطابقة للبحث.")  
            except mysql.connector.Error as err:
               print("❌ خطأ أثناء الاتصال بقاعدة البيانات:", err)
            finally:
               if conn.is_connected():
                  SQL_SEARCH.close()
                  conn.close()
#=====================function change combobox=========================
    def search_transp_changed(self):
         #regex_AR = QtCore.QRegularExpression(r"^[\u0600-\u06FF\s]+$")
         regex_AR = QtCore.QRegularExpression("^[\u0600-\u06FF\s]+$")
         AR = QtGui.QRegularExpressionValidator(regex_AR)
         #regex_FR = QtCore.QRegularExpression(r"^[A-Za-zÀ-ÿ\s]+$")
         regex_FR= QtCore.QRegularExpression("^[A-Za-zÀ-ÿ\s]+$")
         FR = QtGui.QRegularExpressionValidator(regex_FR)
         if self.search_transp.currentText() == "":
               self.line_valua.setPlaceholderText("إختر نوع البحث أولا")
               self.line_valua.setEnabled(False)
               self.line_valua.clear()
         elif self.search_transp.currentText() == "رقم القيد":
               self.line_valua.setEnabled(True)
               self.line_valua.setPlaceholderText("أدخل رقم القيد")
               self.line_valua.clear()
               self.line_valua.setValidator(QtGui.QIntValidator())  
         elif self.search_transp.currentText() == "اللقب":
               self.line_valua.setEnabled(True)
               self.line_valua.setPlaceholderText("أدخل اللقب")   
               self.line_valua.clear()
               self.line_valua.setValidator(AR) 
         elif self.search_transp.currentText() == "Nom":
               self.line_valua.setEnabled(True)
               self.line_valua.setPlaceholderText("Entrez le nom")   
               self.line_valua.clear()
               self.line_valua.setValidator(FR) 
#=====================add operator=========================
    def call_form_transp(self):
         self.main_window.fun_call_add_op()#calls function in main.py and it calls from_transp.py


