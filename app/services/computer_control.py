import threading, time
try:
    import pyautogui
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = .2
except Exception:
    pyautogui = None

class ComputerController:
    KEYS={"enter","tab","esc","escape","backspace","delete","up","down","left","right","home","end","pageup","pagedown","space"}
    def __init__(self):
        self.enabled=False; self.paused=True; self.manual=True
        self.stopped=False; self.lock=threading.RLock()
    def enable(self):
        if pyautogui is None: raise RuntimeError("Установите pyautogui.")
        self.enabled=True; self.paused=False; self.manual=False; self.stopped=False
    def pause(self): self.paused=True
    def takeover(self): self.manual=True; self.paused=True
    def resume(self):
        if self.stopped: raise RuntimeError("Сеанс остановлен. Включите новый.")
        self.manual=False; self.paused=False
    def stop(self): self.stopped=True; self.enabled=False; self.paused=True
    def screenshot(self):
        if pyautogui is None: raise RuntimeError("pyautogui не установлен")
        return pyautogui.screenshot()
    def action(self, a):
        if not self.enabled or self.paused or self.manual or self.stopped:
            raise RuntimeError("Управление не передано AI или стоит на паузе.")
        t=a.get("type")
        if t=="wait":
            sec=float(a.get("seconds",1))
            if not 0<=sec<=5: raise ValueError("Ожидание ограничено 5 секундами")
            time.sleep(sec); return "Ожидание завершено"
        if t in ("move","click"):
            x,y=int(a["x"]),int(a["y"]); w,h=pyautogui.size()
            if not (0<=x<w and 0<=y<h): raise ValueError("Координаты вне экрана")
            if t=="move": pyautogui.moveTo(x,y,duration=.2)
            else:
                button=a.get("button","left")
                if button not in ("left","right"): raise ValueError("Недопустимая кнопка")
                pyautogui.click(x,y,button=button)
            return "Выполнено: "+t
        if t=="type":
            s=str(a.get("text",""))
            if len(s)>500: raise ValueError("Лимит ввода — 500 символов")
            pyautogui.write(s,interval=.01); return "Текст введён"
        if t=="key":
            key=str(a.get("key","")).lower()
            if key not in self.KEYS: raise ValueError("Клавиша не разрешена")
            pyautogui.press(key); return "Нажата "+key
        raise ValueError("Тип действия не разрешён")
