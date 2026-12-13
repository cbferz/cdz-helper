import asyncio
from pathlib import Path
from PySide6.QtCore import QThread, Signal, Qt, QUrl
from PySide6.QtGui import QFont, QDesktopServices
from PySide6.QtWidgets import *
from .services.assistant import solve
from .services.computer_control import ComputerController
from .db import init_db,save,history

STYLE="""QMainWindow,QWidget{background:#17191e;color:#e8eaf0;font-family:'Segoe UI';}
QFrame#panel{background:#20232b;border:1px solid #303541;border-radius:12px;}
QTextEdit,QListWidget{background:#121419;color:#edf0f5;border:1px solid #353b48;border-radius:8px;padding:8px;}
QPushButton{background:#303746;color:white;border:1px solid #414a5b;border-radius:8px;padding:8px;}
QPushButton:hover{background:#46536a;} QPushButton#primary{background:#657fae;border:0;font-weight:600;}
QLabel#muted{color:#9ba3b2;} QTabWidget::pane{border:1px solid #303541;}
QTabBar::tab{background:#20232b;padding:9px;} QTabBar::tab:selected{background:#39445a;}"""

class Job(QThread):
    progress=Signal(str); done=Signal(object); error=Signal(str)
    def __init__(self,q,imgs): super().__init__(); self.q=q; self.imgs=imgs
    def run(self):
        try: self.done.emit(asyncio.run(solve(self.q,self.imgs,self.progress.emit)))
        except Exception as e: self.error.emit(str(e))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); init_db(); self.setWindowTitle("ЦДЗ Helper"); self.resize(1120,760); self.setMinimumSize(900,620)
        self.images=[]; self.controller=ComputerController(); self.build(); self.setStyleSheet(STYLE)
    def build(self):
        root=QVBoxLayout(); root.setContentsMargins(20,18,20,18)
        header=QHBoxLayout(); title=QLabel("ЦДЗ Helper"); title.setFont(QFont("Segoe UI",22,QFont.Bold)); header.addWidget(title)
        header.addStretch(); self.status=QLabel("Готов к работе"); self.status.setObjectName("muted"); header.addWidget(self.status); root.addLayout(header)
        split=QSplitter()
        left=QFrame(); left.setObjectName("panel"); lv=QVBoxLayout(left); lv.addWidget(QLabel("Задание"))
        self.question=QTextEdit(); self.question.setPlaceholderText("Вставьте условие задания…"); lv.addWidget(self.question,1)
        row=QHBoxLayout(); b=QPushButton("Добавить фотографии"); b.clicked.connect(self.add_images); row.addWidget(b)
        c=QPushButton("Очистить"); c.clicked.connect(self.clear_images); row.addWidget(c); lv.addLayout(row)
        self.image_list=QListWidget(); self.image_list.setMaximumHeight(90); lv.addWidget(self.image_list)
        go=QPushButton("Найти ответ и проверить"); go.setObjectName("primary"); go.clicked.connect(self.start); lv.addWidget(go); self.go=go
        self.progress=QProgressBar(); self.progress.setRange(0,0); self.progress.hide(); lv.addWidget(self.progress); split.addWidget(left)
        right=QFrame(); right.setObjectName("panel"); rv=QVBoxLayout(right); tabs=QTabWidget()
        self.answer=QTextEdit(); self.answer.setReadOnly(True); self.verify=QTextEdit(); self.verify.setReadOnly(True); self.sources=QListWidget()
        self.sources.itemDoubleClicked.connect(lambda i: QDesktopServices.openUrl(QUrl(i.data(Qt.UserRole))))
        tabs.addTab(self.answer,"Ответ"); tabs.addTab(self.verify,"Проверка"); tabs.addTab(self.sources,"Источники")
        control=QWidget(); cv=QVBoxLayout(control); cv.addWidget(QLabel("Автономное управление компьютером"))
        cv.addWidget(QLabel("Ручной перехват и аварийная остановка доступны в любой момент. Перемещение курсора в левый верхний угол — failsafe PyAutoGUI."))
        cr=QHBoxLayout()
        for label,fn in [("Включить",self.enable_pc),("Пауза",self.pause_pc),("Перехватить",self.takeover_pc),("Вернуть AI",self.resume_pc),("Стоп",self.stop_pc),("Скриншот",self.screenshot)]:
            x=QPushButton(label); x.clicked.connect(fn); cr.addWidget(x)
        cv.addLayout(cr); self.pc_log=QTextEdit(); self.pc_log.setReadOnly(True); cv.addWidget(self.pc_log,1); tabs.addTab(control,"Управление ПК")
        rv.addWidget(tabs,1); actions=QHBoxLayout(); h=QPushButton("История"); h.clicked.connect(self.show_history); actions.addWidget(h); actions.addStretch()
        cp=QPushButton("Копировать ответ"); cp.clicked.connect(self.answer.copy); actions.addWidget(cp); rv.addLayout(actions); split.addWidget(right); split.setSizes([420,650])
        root.addWidget(split,1); foot=QLabel("AI может ошибаться. Проверяйте вычисления и первоисточники."); foot.setObjectName("muted"); root.addWidget(foot)
        w=QWidget(); w.setLayout(root); self.setCentralWidget(w)
    def add_images(self):
        paths,_=QFileDialog.getOpenFileNames(self,"Фотографии","","Images (*.png *.jpg *.jpeg *.bmp *.webp)")
        for p in paths:
            if p not in self.images: self.images.append(p); self.image_list.addItem(Path(p).name)
    def clear_images(self): self.images=[]; self.image_list.clear()
    def start(self):
        q=self.question.toPlainText().strip()
        if not q and not self.images: QMessageBox.information(self,"Задание","Введите текст или добавьте фото."); return
        self.go.setEnabled(False); self.progress.show(); self.answer.clear(); self.verify.clear(); self.sources.clear()
        self.job=Job(q,list(self.images)); self.job.progress.connect(self.status.setText); self.job.done.connect(self.done); self.job.error.connect(self.failed); self.job.start()
    def done(self,r):
        a,v,src=r; self.answer.setPlainText(a); self.verify.setPlainText(v)
        for i,s in enumerate(src,1):
            item=QListWidgetItem(f"{i}. {s['title']}\\n{s['url']}"); item.setData(Qt.UserRole,s["url"]); self.sources.addItem(item)
        save(self.question.toPlainText(),a,v); self.finish()
    def failed(self,e): QMessageBox.warning(self,"Ошибка",e); self.finish()
    def finish(self): self.go.setEnabled(True); self.progress.hide(); self.status.setText("Готово")
    def log(self,s): self.pc_log.append(s)
    def enable_pc(self):
        try: self.controller.enable(); self.log("Сеанс управления включён.")
        except Exception as e: QMessageBox.warning(self,"Управление ПК",str(e))
    def pause_pc(self): self.controller.pause(); self.log("Пауза.")
    def takeover_pc(self): self.controller.takeover(); self.log("Ручное управление активировано.")
    def resume_pc(self):
        try: self.controller.resume(); self.log("Управление возвращено AI.")
        except Exception as e: QMessageBox.warning(self,"Управление ПК",str(e))
    def stop_pc(self): self.controller.stop(); self.log("Аварийная остановка.")
    def screenshot(self):
        try:
            im=self.controller.screenshot(); p,_=QFileDialog.getSaveFileName(self,"Скриншот","screen.png","PNG (*.png)")
            if p: im.save(p); self.log("Скриншот сохранён: "+p)
        except Exception as e: QMessageBox.warning(self,"Скриншот",str(e))
    def show_history(self):
        rows=history()
        if not rows: QMessageBox.information(self,"История","История пока пуста."); return
        msg="\\n\\n".join(f"{r[3]}\\n{r[0][:250]}\\n{r[1][:350]}" for r in rows)
        QMessageBox.information(self,"История",msg[:10000])
