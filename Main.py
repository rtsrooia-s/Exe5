import os
import sys
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QSlider,
    QDoubleSpinBox,
    QPushButton,
    QApplication,
)
from PySide6.QtCore import Qt
from About import AboutWindow
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow(self)
        self.graph_window = GraphWindow(self)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setGeometry(200, 120, 940, 620)

        css_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())

        # Conductivity (Top Center)
        self.cond_label = QLabel("Conductivity", self)
        self.cond_label.setAlignment(Qt.AlignCenter)
        self.cond_label.setGeometry(400, 25, 140, 30)

        self.cond_input = QDoubleSpinBox(self)
        self.cond_input.setRange(0.01, 100.0)
        self.cond_input.setDecimals(2)
        self.cond_input.setValue(1.00)
        self.cond_input.setSuffix(" J/s°C")
        self.cond_input.setGeometry(400, 60, 140, 38)

        # Body 1 Visuals (Left)
        self.slider1 = QSlider(Qt.Vertical, self)
        self.slider1.setRange(0, 300)
        self.slider1.setValue(200)
        self.slider1.setGeometry(65, 115, 35, 250)

        self.body1_box = QLabel(self)
        self.body1_box.setObjectName("body1")
        self.body1_box.setGeometry(125, 115, 190, 250)

        # Conducting Bridge (Center)
        self.bridge_bar = QLabel(self)
        self.bridge_bar.setObjectName("bridge")
        self.bridge_bar.setGeometry(315, 215, 310, 50)

        # Body 2 Visuals (Right)
        self.body2_box = QLabel(self)
        self.body2_box.setObjectName("body2")
        self.body2_box.setGeometry(625, 115, 190, 250)

        self.slider2 = QSlider(Qt.Vertical, self)
        self.slider2.setRange(0, 300)
        self.slider2.setValue(0)
        self.slider2.setGeometry(840, 115, 35, 250)

        # Body 1 Inputs (Bottom Left)
        self.temp1_label = QLabel("Temp.", self)
        self.temp1_label.setGeometry(65, 405, 80, 36)

        self.temp1_input = QDoubleSpinBox(self)
        self.temp1_input.setRange(0.0, 300.0)
        self.temp1_input.setDecimals(1)
        self.temp1_input.setValue(200.0)
        self.temp1_input.setSuffix(" °C")
        self.temp1_input.setReadOnly(True)
        self.temp1_input.setGeometry(155, 405, 155, 36)

        self.mass1_label = QLabel("Mass", self)
        self.mass1_label.setGeometry(65, 455, 80, 36)

        self.mass1_input = QDoubleSpinBox(self)
        self.mass1_input.setRange(0.10, 1000.0)
        self.mass1_input.setDecimals(2)
        self.mass1_input.setValue(10.00)
        self.mass1_input.setSuffix(" kg")
        self.mass1_input.setGeometry(155, 455, 155, 36)

        self.cap1_label = QLabel("H. Cap.", self)
        self.cap1_label.setGeometry(65, 505, 80, 36)

        self.cap1_input = QDoubleSpinBox(self)
        self.cap1_input.setRange(0.01, 100.0)
        self.cap1_input.setDecimals(2)
        self.cap1_input.setValue(0.40)
        self.cap1_input.setSuffix(" J/kg°C")
        self.cap1_input.setGeometry(155, 505, 155, 36)

        # Control Buttons (Bottom Center)
        self.start_btn = QPushButton("Start", self)
        self.start_btn.setObjectName("startBtn")
        self.start_btn.setCheckable(True)
        self.start_btn.setGeometry(395, 400, 150, 46)

        self.graphs_btn = QPushButton("Graphs", self)
        self.graphs_btn.setGeometry(395, 460, 150, 46)
        self.graphs_btn.clicked.connect(self.graph_window.show)

        self.about_btn = QPushButton("About", self)
        self.about_btn.setGeometry(395, 520, 150, 46)
        self.about_btn.clicked.connect(self.about_window.show)

        # Body 2 Inputs (Bottom Right)
        self.temp2_input = QDoubleSpinBox(self)
        self.temp2_input.setRange(0.0, 300.0)
        self.temp2_input.setDecimals(1)
        self.temp2_input.setValue(0.0)
        self.temp2_input.setSuffix(" °C")
        self.temp2_input.setReadOnly(True)
        self.temp2_input.setGeometry(630, 405, 155, 36)

        self.temp2_label = QLabel("Temp.", self)
        self.temp2_label.setGeometry(800, 405, 80, 36)

        self.mass2_input = QDoubleSpinBox(self)
        self.mass2_input.setRange(0.10, 1000.0)
        self.mass2_input.setDecimals(2)
        self.mass2_input.setValue(10.00)
        self.mass2_input.setSuffix(" kg")
        self.mass2_input.setGeometry(630, 455, 155, 36)

        self.mass2_label = QLabel("Mass", self)
        self.mass2_label.setGeometry(800, 455, 80, 36)

        self.cap2_input = QDoubleSpinBox(self)
        self.cap2_input.setRange(0.01, 100.0)
        self.cap2_input.setDecimals(2)
        self.cap2_input.setValue(0.40)
        self.cap2_input.setSuffix(" J/kg°C")
        self.cap2_input.setGeometry(630, 505, 155, 36)

        self.cap2_label = QLabel("H. Cap.", self)
        self.cap2_label.setGeometry(800, 505, 80, 36)

        # Connect Sliders to Read-Only Temperature Displays
        self.slider1.valueChanged.connect(self.temp1_input.setValue)
        self.slider2.valueChanged.connect(self.temp2_input.setValue)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())