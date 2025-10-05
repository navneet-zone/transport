import pyautogui
import time

time.sleep(5)

for i in range(45):
    pyautogui.press('down')
    pyautogui.hotkey('ctrl', 'x')
    pyautogui.press('up')
    pyautogui.press('right')
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('down')
    pyautogui.press('down')
    pyautogui.press('left')
