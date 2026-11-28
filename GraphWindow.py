import os
import sys
from PySide6.QtWidgets import QWidget, QPushButton, QComboBox, QApplication
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.setGeometry(260, 160, 860, 560)

        css_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())

        self.figure = Figure()
        self.ax = self.figure.add_subplot(111)
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")

        self.canvas = FigureCanvas(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(30, 30, 560, 500)

        self.body_combo = QComboBox(self)
        self.body_combo.addItems(["Body 1", "Body 2"])
        self.body_combo.setGeometry(620, 40, 200, 42)

        self.draw_btn = QPushButton("Draw", self)
        self.draw_btn.setGeometry(620, 105, 200, 48)

        self.clear_btn = QPushButton("Clear", self)
        self.clear_btn.setGeometry(620, 170, 200, 48)

        self.export_btn = QPushButton("Export to CSV", self)
        self.export_btn.setGeometry(620, 235, 200, 48)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow()
    window.show()
    sys.exit(app.exec())