import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction, qApp

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Окно с меню')
        self.setGeometry(300, 300, 300, 200)

        menubar = self.menuBar()
        file_menu = menubar.addMenu('File')

        exit_action = QAction('Выход', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.setStatusTip('Закрыть приложение')
        exit_action.triggered.connect(qApp.quit)

        file_menu.addAction(exit_action)

        self.statusBar().showMessage('Готов')

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()