from kaifeng_weather import  dayweather,nightweather,timeweather
import sys
from PyQt6.QtWidgets import QApplication,QMainWindow,QTextEdit
from PyQt6.QtGui import QAction
from PyQt6.QtCore import QThread,pyqtSignal
oneday_URL='https://www.weather.com.cn/weather1d/101180801.shtml'
sevsenday_URL="https://www.weather.com.cn/weather/101180801.shtml"
fiftheenday_URL="https://www.weather.com.cn/weather15d/101180801.shtml"
FUC={"当前":timeweather,"白天":dayweather,"夜晚":nightweather}
class Robot(QThread):
    done=pyqtSignal(dict)
    filed=pyqtSignal(str)
    def __init__(self,url,fuc):
        super().__init__()
        self.url=url
        self.fuc=fuc
    def run(self):
        try:
                self.done.emit(self.fuc(self.url))
        except Exception as e:
              self.filed.emit(str(e))
class windows(QMainWindow):
    def __init__(self):
        
        super().__init__()
        self.robot=None
        self.initUI()
    def initUI(self):
        menubar=self.menuBar()
        File=menubar.addMenu("请选择想得到的天气时间")

        actime=QAction("当前",self)
        acday=QAction('白天',self)
        acnight=QAction('夜晚',self)

        File.addAction(actime)
        File.addAction(acday)
        File.addAction(acnight)
        actime.triggered.connect(self.timeopt)
        acday.triggered.connect(self.timeopt)
        acnight.triggered.connect(self.timeopt)


        self.Frame_show=QTextEdit(self)
        self.Frame_show.move(100,150)

        self.setGeometry(300,300,300,300)
        self.show()
    def timeopt(self):
        
        if self.robot is not None and self.robot.isRunning():
             return
        action=self.sender()
        self.robot=Robot(oneday_URL,FUC[action.text()])
        self.Frame_show.setText("正在加载中......")
        self.robot.done.connect(self.Done)
        self.robot.filed.connect(self.Filed)
        self.robot.start()
    def Done(self,e):
         self.Frame_show.setText("温度是"+e['温度']+"℃")
    def Filed(self,e):
         self.Frame_show.setText("出现"+e+"的错误")

def main():
      app=QApplication(sys.argv)
      win=windows()
      sys.exit(app.exec())
if __name__=="__main__":
      main()
        


        
