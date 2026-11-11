import win32gui
import  win32process
import psutil
def get_activity():
    hwnd=win32gui.GetForegroundWindow()
    title=win32gui.GetWindowText(hwnd)
    _,pid=win32process.GetWindowThreadProcessId(hwnd)
    try:
        name=psutil.Process(pid).name()
    except:
        name="未知"
    return name,title