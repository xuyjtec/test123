import win32gui
import win32con
import time
import pyautogui

# 找到WPS窗口
hwnd = win32gui.FindWindow(None, '1.pdf - WPS Office')
print(f"WPS hwnd: {hwnd}")

if hwnd:
    # 把WPS窗口放到前台
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(hwnd)
    time.sleep(3)
    
    # 获取窗口位置
    rect = win32gui.GetWindowRect(hwnd)
    print(f"WPS窗口位置: {rect}")
    
    # 截取整个WPS窗口
    left, top, right, bottom = rect
    screenshot = pyautogui.screenshot(region=(left, top, right-left, bottom-top))
    screenshot.save(r'C:\Users\Administrator\Desktop\33\wps_doc.png')
    print(f"窗口截图已保存: {screenshot.size}")
    
    # 获取文档区域（去掉工具栏，大约从y=200开始）
    doc_screenshot = pyautogui.screenshot(region=(left, top+200, right-left, bottom-top-200))
    doc_screenshot.save(r'C:\Users\Administrator\Desktop\33\wps_content.png')
    print(f"文档区域截图已保存: {doc_screenshot.size}")
else:
    print("未找到WPS窗口")
