from Balayeurv1_1 import Balayeur
from PyQt5.QtWidgets import*
from PyQt5.QtGui import QIcon
import os

class Interface:
    def __init__(self,app):
        
        self.old = []
        self.test = False
        
        self.lieu_de_travail = os.getcwd()
        
        self.app = app
        
        self.layout = QFormLayout()
        self.window = QWidget()
        self.window.resize(1000,1000)
        self.window.setWindowTitle("ext Manager")
        
        self.bal_cre = False
        self.applied = False

        try:
            self.logo=os.path.join(os.path.dirname(__file__),"logo.png")
            self.window.setWindowIcon(QIcon(self.logo))
        except Exception as t:
            return t
        
        self.chemin = QLineEdit()
        self.chemin.setPlaceholderText(f"{self.lieu_de_travail}")
        
        self.valider_chemin = QPushButton("Valider")
        self.valider_chemin.clicked.connect(self.change_chemin)
        
        
        self.affi = QPlainTextEdit()
        self.affi.setReadOnly(True)
        self.affi.setPlaceholderText("log des changements...")
        
        self.bouton_range = QPushButton("Proposition de rangement")
        self.bouton_range.clicked.connect(self.arranger)
        
        self.vider = QPushButton("Nettoyer")
        self.vider.setObjectName("Nettoyer")
        self.vider.clicked.connect(self.nett)
        
        self.appliquer = QPushButton("Appliquer les changements")
        self.appliquer.setObjectName("Appliquer")
        self.appliquer.clicked.connect(self._appli)
        
        self.layout.addRow(self.chemin)
        self.layout.addRow(self.valider_chemin)
        self.layout.addRow(self.affi)
        self.layout.addRow(self.bouton_range)
        self.layout.addRow(self.vider, self.appliquer)
        self.window.setLayout(self.layout)
        
        
    def launch(self):
        self.window.show()
        self.app.exec_()
    
    def change_chemin(self):
        try:
            chem = self.chemin.text()
            self.chemin.setText("")
            os.chdir(chem)
            self.lieu_de_travail = os.getcwd()
            print(self.lieu_de_travail)
            self.chemin.setPlaceholderText(self.lieu_de_travail)
            self.op = Balayeur()
            self.bal_cre = True
            
        except Exception as qlq:
            a = QErrorMessage(self.window)
            a.resize(400,400)
            a.showMessage(str(qlq))
            a.exec_()
        
    
    def arranger(self):
        if self.bal_cre :
            try:
                self.op.trie()
                propos = self.op.propose()
                self.affi.setPlainText(propos)
                
            except Exception as ary:
                b = QErrorMessage(self.window)
                b.resize(400,400)
                b.showMessage(str(ary))
                b.exec_()  
        else: 
            self.op = Balayeur()
            try:
                self.op.trie()
                propos = self.op.propose()
                self.affi.setPlainText(propos)
                
            except Exception as ary:
                b = QErrorMessage(self.window)
                b.resize(400,400)
                b.showMessage(str(ary))
                b.exec_()
    
    def nett(self):
        if self.applied :
            if "'" in self.affi.toPlainText():
                self.old.append(self.affi.toPlainText())
            self.affi.setPlainText("")
            self.affi.setPlaceholderText(f"logs changements récents : \n\n{self.old[-1]}")
        else:
            self.affi.setPlainText("")
            
    def _appli(self):
        if self.test :
            
            self.old.append(self.affi.toPlainText())
            fr = QErrorMessage(self.window)
            fr.showMessage("Important : Modifications appliquées !")
            self.affi.setPlaceholderText(f"logs changements récents : \n\n{self.old[-1]}")
            self.affi.setPlainText("")
            fr.exec_()
            self.applied = True
        else:
            self.old.append(self.affi.toPlainText())
            fr = QErrorMessage(self.window)
            self.op.fait_la_propo()
            fr.showMessage("Important : Modifications appliquées !")
            self.affi.setPlaceholderText(f"logs changements récents : \n\n{self.old[-1]}")
            self.affi.setPlainText("")
            fr.exec_()
            self.applied = True
            
if __name__ == "__main__":
    app = QApplication([])
    app.setStyleSheet("""

QWidget {
background-color: #E5E4E2;
}

QLineEdit {
    background-color: #ffffff;
    border: 1px solid;
    border-radius: 10px;
    padding: 6px 12px;
}

QLineEdit:focus {
    border: 2px solid black;
}

QPlainTextEdit {
    background-color: #ffffff;
    color: #232323;
    border: 1px solid #e2dcd5;
    border-radius: 20px;
    padding: 20px;
}

QPlainTextEdit:focus {
    border: 1.5px solid gray;
}

QPushButton {
    background-color: #696969;
    color: #ffffff;
    border-radius: 15px;
    padding: 10px 20px;
}

QPushButton:hover {
    background-color: #525252;
    color: #ffffff;
    border-radius: 15px;
    padding: 10px 20px;
}

QPushButton#Nettoyer {
    background-color: #b91c1c;
    color: #ffffff;
    border-radius: 15px;
    padding: 10px 20px;
}

QPushButton#Nettoyer:hover {
    background-color: #991b1b;
}

QPushButton#Nettoyer:pressed {
    background-color: #7f1d1d;
}""")
    
    Arer = Interface(app)
    Arer.launch()