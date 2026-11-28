import os
import sys
import csv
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
        self.ax.grid(True)

        self.canvas = FigureCanvas(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(30, 30, 560, 500)

        self.body_combo = QComboBox(self)
        self.body_combo.addItems(["Body 1", "Body 2"])
        self.body_combo.setGeometry(620, 40, 200, 42)

        self.draw_btn = QPushButton("Draw", self)
        self.draw_btn.setGeometry(620, 105, 200, 48)
        self.draw_btn.clicked.connect(self.draw_graph)

        self.clear_btn = QPushButton("Clear", self)
        self.clear_btn.setGeometry(620, 170, 200, 48)
        self.clear_btn.clicked.connect(self.clear_graph)

        self.export_btn = QPushButton("Export to CSV", self)
        self.export_btn.setGeometry(620, 235, 200, 48)
        self.export_btn.clicked.connect(self.export_to_csv)

    def draw_graph(self):
        if self.main_window is None:
            return
        if len(self.main_window.time_history) == 0:
            return

        selected_body = self.body_combo.currentText()
        if selected_body == "Body 1":
            self.ax.plot(
                self.main_window.time_history,
                self.main_window.body1_temp_history,
                color="red",
                linewidth=2,
                label="Body 1",
            )
        else:
            self.ax.plot(
                self.main_window.time_history,
                self.main_window.body2_temp_history,
                color="blue",
                linewidth=2,
                label="Body 2",
            )

        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.set_title("Temperature vs. Time")
        self.ax.grid(True)
        self.ax.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.grid(True)
        self.canvas.draw()

    def export_to_csv(self):
        if self.main_window is None:
            return
        if len(self.main_window.time_history) == 0:
            return

        csv_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "experiment_data.csv"
        )
        with open(csv_path, mode="w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(["Time (s)", "Body 1 Temperature (C)", "Body 2 Temperature (C)"])
            for i in range(len(self.main_window.time_history)):
                writer.writerow([
                    self.main_window.time_history[i],
                    self.main_window.body1_temp_history[i],
                    self.main_window.body2_temp_history[i],
                ])

        os.startfile(csv_path)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow()
    window.show()
    sys.exit(app.exec())