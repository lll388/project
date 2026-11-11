import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication,QWidget,QLabel,QMenu,QMessageBox,QInputDialog
from PyQt6.QtCore import Qt,QTimer,QPoint,QSize,QThread,pyqtSignal
from PyQt6.QtGui import QMovie,QImageReader,QAction,QIcon
from ai_response import ai_worker as AiClass
from random import randint
from activity import get_activity
if hasattr(sys, '_MEIPASS'):                        
    root = Path(sys._MEIPASS)
else:                                               
    root = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from weather.weather_robot import timeweather

EXIT_ICON=str(root/'icon'/'exit.png')
PLAY_ICON=str(root/'icon'/'play.png')
SEARCH_ICON=str(root/'icon'/'search.png')
WALK_ICON=str(root/"icon"/'walk.png')
IDLE_GIF=str(root/'movie'/'idle.gif')
PRESS_GIF=str(root/'movie'/'press.gif')
PLAY_GIF=str(root/'movie'/'play.gif')
HIGH_GIF=str(root/'movie'/'high.gif')
LOW_GIF=str(root/'movie'/'low.gif')
DRAG_GIF =str(root/'movie'/'drag.gif')
STRIK_GIF=str(root/'movie'/'strik.gif')
oneday_URL='https://www.weather.com.cn/weather1d/101180801.shtml'
SCALE=0.3

ai_worker=AiClass()
class Ai_Worker(QThread):
    ok=pyqtSignal(str)
    no=pyqtSignal(str)
    def __init__(self,prompt,parent=None):
        super().__init__(parent)
        self.prompt=prompt
    def run(self):
        try:
            self.ok.emit(ai_worker.ask(self.prompt))
        except Exception as e:
            self.no.emit(f'{e}')

class WeatherWorker(QThread):
    ok=pyqtSignal(dict)
    no=pyqtSignal(str)
    def __init__(self,url,parent=None):
        super().__init__(parent)
        self.url=url
    def run(self):
        try:
            self.ok.emit(timeweather(self.url))
        except Exception as e:
            self.no.emit(f'{e}')


class DeskPet(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint|
            Qt.WindowType.WindowStaysOnTopHint|
            Qt.WindowType.Tool
            
        )
        
        self.LIKE_NUM=0
        self.weather={}
        self.weatherworker=None
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.moved=False
        self.SIZE=self.get_size(IDLE_GIF)
        self.resize(self.SIZE.width(),self.SIZE.height()+70)
        self.state="idle"
        self.drag_pos=QPoint()
        self.position_mouse=QPoint()
        
        
#随机触发器
        self.ai_thread=None
        self.ai_timer=QTimer(self)
        self.ai_timer.setSingleShot(True)
        self.ai_timer.timeout.connect(self.ai_random)
        if self.state=="idle":
            self.ai_timer.start(randint(5000,15000))
    
            

#不断触发移动的计时器
        self.move_timer=QTimer(self)
        self.move_timer.setInterval(16)
        self.move_timer.timeout.connect(self.walking)
#回退初始计时器
        self.pet_timer=QTimer(self)
        self.pet_timer.setSingleShot(True)
        self.pet_timer.timeout.connect(self.back_to_idle)

#主标签框
        self.pet_label=QLabel(self)
        self.pet_label.setGeometry(0,70,self.SIZE.width(),self.SIZE.height())
        self.pet_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
#聊天框
        self.cheet_label=QLabel(self)
        self.cheet_label.setStyleSheet("""
    QLabel {
        background-color: rgba(255, 255, 255, 230);
        color: #333;
        border-radius: 10px;
        padding: 8px 12px;
        font-size: 13px;
    }
""")
        self.cheet_label.setWordWrap(True)
        self.cheet_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cheet_label.hide()
#聊天框计时器
        self.cheet_timer=QTimer(self)
        self.cheet_timer.setSingleShot(True)
        self.cheet_timer.timeout.connect(self.cheet_label.hide)

#设置初始
        self.movie=QMovie(IDLE_GIF)#待机
        self.movie.setScaledSize(self.SIZE) 
        self.pet_label.setMovie(self.movie)
        self.movie.start()

        
        

#尺寸
    def get_size(self,gif):
        size=QImageReader(gif).size()
        return QSize(int(size.width()*SCALE),int(size.height()*SCALE))
    
#改图片
    def change_gif(self,gif_path):
        self.movie.stop()
        self.movie.setFileName(gif_path)
        self.movie.setScaledSize(self.SIZE) 
        self.movie.start()
#计时器连接的回退槽
    def back_to_idle(self):
        self.state='idle'
        self.change_gif(IDLE_GIF)#待机gif
        #鼠标函数
#点击
    def mousePressEvent(self,e):
        if e.button()==Qt.MouseButton.LeftButton:
            self.moved=False
            self.position_mouse=e.globalPosition().toPoint()
            self.drag_pos=e.globalPosition().toPoint()-self.frameGeometry().topLeft()
            if self.moved is not True:
                self.LIKE_NUM=self.LIKE_NUM+1
                self.say("好舒服喵")
                self.move_timer.stop()
                self.state="press"
                self.change_gif(PRESS_GIF)#点击的gif
                self.pet_timer.start(1500)
#移动
    def mouseMoveEvent(self, e):
        if e.buttons()==Qt.MouseButton.LeftButton:
            if (e.globalPosition().toPoint()-self.position_mouse).manhattanLength()>5:
                self.state='move'
                self.moved=True
                self.say('哒咩')
                self.change_gif(DRAG_GIF)#拖动的gif
                
            self.move(e.globalPosition().toPoint()-self.drag_pos)
#松开
    def mouseReleaseEvent(self, e):
        if e.button()==Qt.MouseButton.LeftButton and self.moved is not True and self.state!='press':
            self.state='idle'
            self.back_to_idle()

        
                



# 右键
    def contextMenuEvent(self, e):
        cmenu=QMenu(self) 
        play_Action=QAction(QIcon(PLAY_GIF),'看手机',self)
        check_Action=QAction(QIcon(SEARCH_ICON),'查询好感',self)
        walk_Action=QAction(QIcon(WALK_ICON),'移动',self)
        exit_Action=QAction(QIcon(EXIT_ICON),'退出',self)
        weather_Action=QAction('查询天气',self)
        cheet_Action=QAction('聊天',self)
        cmenu.addAction(play_Action)
        cmenu.addAction(check_Action)
        cmenu.addAction(walk_Action)
        cmenu.addAction(weather_Action)
        cmenu.addAction(cheet_Action)
        cmenu.addAction(exit_Action)
        action=cmenu.exec(self.mapToGlobal(e.pos()))
        if action==play_Action:
            self.play_fuc()
        elif action==check_Action:
            self.check_fuc()
        elif action==walk_Action:
           self.walk_fuc()
        
        elif action==weather_Action:
            self.weather_fuc()
        elif action==cheet_Action:
            self.cheet_fuc()
        elif action==exit_Action:
            QApplication.instance().quit()

    def play_fuc(self):
        self.move_timer.stop()
        self.say("原...gbc启动")
        self.change_gif(PLAY_GIF)#玩gif
        self.state='play'
        self.pet_timer.start(1500)
        
    def check_fuc(self):
        self.move_timer.stop()
        if self.LIKE_NUM<=10:
            self.say(f'好感太低了喵,才{self.LIKE_NUM}')
            self.change_gif(LOW_GIF)
            self.pet_timer.start(1500)
        else:
            self.say(f'不赖,居然有{self.LIKE_NUM}点好感')
            self.change_gif(HIGH_GIF)
            self.pet_timer.start(1500)
        
        
    def walk_fuc(self):
        self.state='walk'
        self.pet_timer.stop()        
        self.move_timer.start()
        self.change_gif(IDLE_GIF)#散步gif
        
        
        
    def walking (self):
        self.position=self.frameGeometry().topLeft()
        if self.position.x()!=0 and self.position.x()>0:
            self.move(self.position.x()-1,self.position.y())
        else:
            self.move_timer.stop()
            self.say("怎么有堵墙")
            self.change_gif(STRIK_GIF)
            self.pet_timer.start(1500)

    def weather_fuc(self):
        self.weather_refresh()

    def cheet_fuc(self):
        text,ok=QInputDialog.getText(self,'想聊什么',"你好")
        if ok and text.strip():
            self.ai_start(text)
    def ai_random(self):
            name,title=get_activity()
            prompt=f'正在使用{name}，窗口标题是{title},根据这个说点什么'
            self.ai_start(prompt)
                
#聊天框
    def say(self,text):
        self.cheet_label.setText(text)
        self.cheet_label.setFixedWidth(100)
        self.cheet_label.adjustSize()
        
        y=self.pet_label.width()-self.cheet_label.width()
        self.cheet_label.move(0,y)
        self.cheet_label.show()
        self.cheet_timer.start(3000)

    def weather_refresh(self):
        if self.weatherworker is not None and self.weatherworker.isRunning():
            return
        self.weatherworker = WeatherWorker(oneday_URL)
        self.weatherworker.ok.connect(self.weather_date_ok)
        self.weatherworker.no.connect(self.weather_date_no)
        self.weatherworker.start()

    def weather_date_ok(self, data):
        self.weather = data
        self.say(f"当前{data.get('温度')}度")

    def weather_date_no(self, msg):
        self.say(f"天气没查到…{msg}")

    def ai_start(self,word):
        if self.ai_thread is not None and self.ai_thread.isRunning():
            self.say('思考ing')
                
            return
        self.ai_thread=Ai_Worker(word)
        self.ai_thread.ok.connect(self.ai_ok)
        self.ai_thread.no.connect(self.ai_no)
        self.ai_thread.start()
    def ai_ok(self,word):
        self.say(word)
        self.ai_timer.start(randint(5000,15000))
    def ai_no(self,msg):
        print(msg)
        self.say('出了点问题')
        self.ai_timer.start(randint(5000,15000))
    
        
def main():
    app=QApplication(sys.argv)
    pet=DeskPet()
    app.setQuitOnLastWindowClosed(False)
    pet.show()
    sys.exit(app.exec())
if __name__=="__main__":
    main()
        