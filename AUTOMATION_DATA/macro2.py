import pyautogui
import time

time.sleep(3)

for i in range(40):
    pyautogui.press('down')
    pyautogui.hotkey('shift', 'home')
    pyautogui.hotkey('backspace')
    pyautogui.hotkey('backspace')
    pyautogui.press('down')