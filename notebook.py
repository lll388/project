import sys
from pathlib import Path
from PyQt6.QtWidgets import (QApplication ,QMainWindow,
QTextEdit,QFileDialog,QMenuBar,QStatusBar,QInputDialog)
from PyQt6.QtGui import QAction
class NoteBook(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
    def initUI(self):
        self.textedit=QTextEdit()
        menubar=self.menuBar()
        File=menubar.addMenu('文件')
        save_file=QAction('保存',self)
        open_file=QAction('打开',self)
        File.addAction(save_file)
        File.addAction(open_file)
        
        self.statusbar=self.statusBar()

        save_file.setStatusTip("保存--Ctrl+S")
        save_file.setShortcut("Ctrl+S")
        save_file.triggered.connect(self.Save_file)

        open_file.setStatusTip("打开--Ctrl+O")
        open_file.setShortcut("Ctrl+O")
        open_file.triggered.connect(self.Open_file)

        self.setCentralWidget(self.textedit)
        self.setGeometry(300,300,800,800)
        self.show()
    def Save_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "保存文件", "", "Text files (*.txt)")
        if path:
                with open (path,"w",encoding="utf-8") as f:
                    f.write(self.textedit.toPlainText())
                    self.statusbar.showMessage(f'已保存：{path}')
            
            
    def Open_file(self):
        fname=QFileDialog.getOpenFileName(self,"文件")
        if fname[0]:
            with open(fname[0],'r',encoding='utf-8') as f:
                self.textedit.setText(f.read())
def main():
    app=QApplication(sys.argv)
    notebook=NoteBook()
    sys.exit(app.exec())
if __name__=="__main__":
    main()
