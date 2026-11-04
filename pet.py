import sys
from PyQt6.QtWidgets import QApplication,QWidget,QLabel,QMenu
from PyQt6.QtCore import Qt,QTimer,QPoint,QSize
from PyQt6.QtGui import QMovie,QImageReader,QAction
IDLE_GIF="C://Users//lenovo//Desktop//project//daiji.gif"
PRESS_GIF='C://Users//lenovo//Desktop//project//press.gif'
SCALE=0.3
class DeskPet(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint|
            Qt.WindowType.WindowStaysOnTopHint|
            Qt.WindowType.Tool
            
        )
        self.SIZE=self.get_size(IDLE_GIF)
        self.move_timer=QTimer(self)
        self.move_timer.setInterval(16)
        self.move_timer.timeout.connect(self.walking)

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.resize(self.SIZE)
        self.pet_label=QLabel(self)
        self.pet_label.setGeometry(0,0,self.SIZE.width(),self.SIZE.height())
        self.pet_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.movie=QMovie(IDLE_GIF)#待机
        self.movie.setScaledSize(self.SIZE) 
        self.pet_label.setMovie(self.movie)
        self.movie.start()

        self.state="idle"
        self.drag_pos=QPoint()

        self.pet_timer=QTimer(self)
        self.pet_timer.setSingleShot(True)
        self.pet_timer.timeout.connect(self.back_to_idle)
    def get_size(self,gif):
        size=QImageReader(gif).size()
        return QSize(int(size.width()*SCALE),int(size.height()*SCALE))
    

    def change_gif(self,gif_path):
        self.movie.stop()
        self.movie.setFileName(gif_path)
        self.movie.setScaledSize(self.SIZE) 
        self.movie.start()
    def back_to_idle(self):
        self.state='idle'
        self.change_gif(IDLE_GIF)#待机gif
    def mousePressEvent(self,e):
        if e.button()==Qt.MouseButton.LeftButton:
            self.drag_pos=e.globalPosition().toPoint()-self.frameGeometry().topLeft()
            self.state="pet"
            self.change_gif(PRESS_GIF)#点击的gif
            self.pet_timer.start(1500)
    def mouseMoveEvent(self, e):
        if e.buttons()==Qt.MouseButton.LeftButton:
            self.move(e.globalPosition().toPoint()-self.drag_pos)


    def contextMenuEvent(self, e):
        cmenu=QMenu()
        sleep_Action=QAction('睡觉',self)
        eat_Action=QAction('喂食',self)
        walk_Action=QAction('散步',self)
        exit_Action=QAction('退出',self)
        cmenu.addAction(sleep_Action)
        cmenu.addAction(eat_Action)
        cmenu.addAction(walk_Action)
        cmenu.addAction(exit_Action)
        action=cmenu.exec(self.mapToGlobal(e.pos()))
        if action==sleep_Action:
            self.sleep_fuc()
        if action==eat_Action:
            self.eat_fuc()
        if action==walk_Action:
           self.walk_fuc()
        if action==exit_Action:
            QApplication.instance().quit()
    def sleep_fuc(self):
        self.change_gif('')#睡觉gif
        self.state='sleep'
        self.pet_timer.start(1500)
    def eat_fuc(self):
        self.change_gif('')#喂食gif
        self.state='eat'
        self.pet_timer.start(1500)
    def walk_fuc(self):
        self.state='walk'        
        self.move_timer.start()
        self.change_gif(PRESS_GIF)#散步gif
    def walking (self):
        self.position=self.frameGeometry().topLeft()
        if self.position.x()!=0 and self.position.x()>0:
            self.move(self.position.x()-1,self.position.y())
        else:
            self.move_timer.stop()
            self.back_to_idle()




        
def main():
    app=QApplication(sys.argv)
    pet=DeskPet()
    pet.show()
    sys.exit(app.exec())
if __name__=="__main__":
    main()
        