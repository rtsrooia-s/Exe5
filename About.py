import os
import sys
from PySide6.QtWidgets import QWidget, QLabel, QApplication
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

PROFILE_URL = "https://github.com/rtsrooia-s"
REPO_URL = "https://github.com/rtsrooia-s/Exe5"


class AboutWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.initUI()

    def initUI(self):
        self.setWindowTitle("About")
        self.setGeometry(350, 200, 420, 460)
        self.setStyleSheet("background-color: #f0f2f5; font-family: Arial;")

        self.image_label = QLabel(self)
        self.image_label.setGeometry(120, 30, 180, 180)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet(
            "border: 2px solid #cccccc; background-color: white; border-radius: 8px;"
        )

        base_dir = os.path.dirname(os.path.abspath(__file__))
        pixmap = QPixmap(os.path.join(base_dir, "Rick.webp"))
        if not pixmap.isNull():
            self.image_label.setPixmap(
                pixmap.scaled(170, 170, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )

        self.name_label = QLabel("Rom Tsrooia", self)
        self.name_label.setGeometry(60, 230, 300, 35)
        self.name_label.setAlignment(Qt.AlignCenter)
        self.name_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #222222;")

        self.email_label = QLabel("rtsrooia@gmail.com", self)
        self.email_label.setGeometry(60, 275, 300, 30)
        self.email_label.setAlignment(Qt.AlignCenter)
        self.email_label.setStyleSheet("font-size: 15px; color: #555555;")

        self.profile_label = QLabel(
            f'<a href="{PROFILE_URL}">GitHub Profile</a>', self
        )
        self.profile_label.setGeometry(60, 325, 300, 35)
        self.profile_label.setAlignment(Qt.AlignCenter)
        self.profile_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.profile_label.setOpenExternalLinks(True)

        self.repo_label = QLabel(
            f'<a href="{REPO_URL}">Assignment 5 Repository (Exe5)</a>', self
        )
        self.repo_label.setGeometry(60, 370, 300, 35)
        self.repo_label.setAlignment(Qt.AlignCenter)
        self.repo_label.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.repo_label.setOpenExternalLinks(True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AboutWindow()
    window.show()
    sys.exit(app.exec())
    