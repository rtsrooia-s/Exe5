import os
import sys
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QSlider,
    QDoubleSpinBox,
    QPushButton,
    QComboBox,
    QCheckBox,
    QApplication,
)
from PySide6.QtCore import Qt, QTimer
from Body import Body
from About import AboutWindow
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow(self)
        self.graph_window = GraphWindow(self)

        self.body1 = None
        self.body2 = None
        self.dt = 0.1
        self.current_time = 0.0

        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setGeometry(200, 100, 940, 645)

        css_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())

        self.cond_label = QLabel("Conductivity", self)
        self.cond_label.setAlignment(Qt.AlignCenter)
        self.cond_label.setGeometry(400, 25, 140, 30)

        self.cond_input = QDoubleSpinBox(self)
        self.cond_input.setRange(0.01, 100.0)
        self.cond_input.setDecimals(2)
        self.cond_input.setValue(1.00)
        self.cond_input.setSuffix(" J/s°C")
        self.cond_input.setGeometry(400, 60, 140, 38)

        self.slider1 = QSlider(Qt.Vertical, self)
        self.slider1.setRange(0, 200)
        self.slider1.setValue(200)
        self.slider1.setGeometry(65, 115, 35, 250)

        self.body1_box = QLabel(self)
        self.body1_box.setObjectName("body1")
        self.body1_box.setGeometry(125, 115, 190, 250)

        self.bridge_bar = QLabel(self)
        self.bridge_bar.setObjectName("bridge")
        self.bridge_bar.setGeometry(315, 215, 310, 50)

        self.body2_box = QLabel(self)
        self.body2_box.setObjectName("body2")
        self.body2_box.setGeometry(625, 115, 190, 250)

        self.slider2 = QSlider(Qt.Vertical, self)
        self.slider2.setRange(0, 200)
        self.slider2.setValue(0)
        self.slider2.setGeometry(840, 115, 35, 250)

        self.temp1_label = QLabel("Temp.", self)
        self.temp1_label.setGeometry(65, 405, 80, 36)

        self.temp1_input = QDoubleSpinBox(self)
        self.temp1_input.setRange(0.0, 200.0)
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

        self.mat1_label = QLabel("Material", self)
        self.mat1_label.setGeometry(65, 555, 80, 36)

        self.mat1_combo = QComboBox(self)
        self.mat1_combo.addItems(["Custom", "Copper", "Iron", "Aluminum", "Water"])
        self.mat1_combo.setGeometry(155, 555, 155, 36)
        self.mat1_combo.currentTextChanged.connect(self.material1_changed)

        self.start_btn = QPushButton("Start", self)
        self.start_btn.setObjectName("startBtn")
        self.start_btn.setCheckable(True)
        self.start_btn.setGeometry(395, 400, 150, 46)
        self.start_btn.clicked.connect(self.start_stop_button_method)

        self.graphs_btn = QPushButton("Graphs", self)
        self.graphs_btn.setGeometry(395, 460, 150, 46)
        self.graphs_btn.clicked.connect(self.graph_window.show)

        self.about_btn = QPushButton("About", self)
        self.about_btn.setGeometry(395, 520, 150, 46)
        self.about_btn.clicked.connect(self.about_window.show)

        self.auto_stop_checkbox = QCheckBox("Auto-stop at equilibrium", self)
        self.auto_stop_checkbox.setGeometry(375, 580, 200, 32)

        self.temp2_input = QDoubleSpinBox(self)
        self.temp2_input.setRange(0.0, 200.0)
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

        self.mat2_combo = QComboBox(self)
        self.mat2_combo.addItems(["Custom", "Copper", "Iron", "Aluminum", "Water"])
        self.mat2_combo.setGeometry(630, 555, 155, 36)
        self.mat2_combo.currentTextChanged.connect(self.material2_changed)

        self.mat2_label = QLabel("Material", self)
        self.mat2_label.setGeometry(800, 555, 80, 36)

        self.slider1.valueChanged.connect(self.left_temperature_changed)
        self.slider2.valueChanged.connect(self.right_temperature_changed)

        self.left_temperature_changed()
        self.right_temperature_changed()

    def material1_changed(self):
        material = self.mat1_combo.currentText()
        if material == "Copper":
            self.cap1_input.setValue(0.39)
        elif material == "Iron":
            self.cap1_input.setValue(0.45)
        elif material == "Aluminum":
            self.cap1_input.setValue(0.90)
        elif material == "Water":
            self.cap1_input.setValue(4.18)

    def material2_changed(self):
        material = self.mat2_combo.currentText()
        if material == "Copper":
            self.cap2_input.setValue(0.39)
        elif material == "Iron":
            self.cap2_input.setValue(0.45)
        elif material == "Aluminum":
            self.cap2_input.setValue(0.90)
        elif material == "Water":
            self.cap2_input.setValue(4.18)

    def left_temperature_changed(self):
        temp = self.slider1.value()
        self.temp1_input.setValue(temp)
        red = int((temp / 200) * 255)
        if red > 255:
            red = 255
        if red < 0:
            red = 0
        self.body1_box.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border: 2px solid #333333; border-radius: 6px;"
        )

    def right_temperature_changed(self):
        temp = self.slider2.value()
        self.temp2_input.setValue(temp)
        red = int((temp / 200) * 255)
        if red > 255:
            red = 255
        if red < 0:
            red = 0
        self.body2_box.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border: 2px solid #333333; border-radius: 6px;"
        )

    def start_stop_button_method(self):
        if self.start_btn.isChecked():
            self.start_btn.setText("Stop")
            self.body1 = Body(
                self.mass1_input.value(),
                self.cap1_input.value(),
                self.temp1_input.value(),
            )
            self.body2 = Body(
                self.mass2_input.value(),
                self.cap2_input.value(),
                self.temp2_input.value(),
            )

            self.current_time = 0.0
            self.time_history = []
            self.body1_temp_history = []
            self.body2_temp_history = []

            self.time_history.append(self.current_time)
            self.body1_temp_history.append(self.body1.temperature)
            self.body2_temp_history.append(self.body2.temperature)

            self.timer.start(100)
        else:
            self.start_btn.setText("Start")
            self.timer.stop()

    def timer_method(self):
        sigma = self.cond_input.value()
        T1 = self.body1.temperature
        T2 = self.body2.temperature

        I1 = sigma * (T2 - T1)
        I2 = sigma * (T1 - T2)

        Q1 = I1 * self.dt
        Q2 = I2 * self.dt

        new_T1 = self.body1.add_heat(Q1)
        new_T2 = self.body2.add_heat(Q2)

        self.current_time = round(self.current_time + self.dt, 2)
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_T1)
        self.body2_temp_history.append(new_T2)

        self.slider1.setValue(int(round(new_T1)))
        self.temp1_input.setValue(new_T1)
        red1 = int((new_T1 / 200) * 255)
        if red1 > 255:
            red1 = 255
        if red1 < 0:
            red1 = 0
        self.body1_box.setStyleSheet(
            f"background-color: rgb({red1}, 0, 0); border: 2px solid #333333; border-radius: 6px;"
        )

        self.slider2.setValue(int(round(new_T2)))
        self.temp2_input.setValue(new_T2)
        red2 = int((new_T2 / 200) * 255)
        if red2 > 255:
            red2 = 255
        if red2 < 0:
            red2 = 0
        self.body2_box.setStyleSheet(
            f"background-color: rgb({red2}, 0, 0); border: 2px solid #333333; border-radius: 6px;"
        )

        if self.auto_stop_checkbox.isChecked() and abs(new_T1 - new_T2) < 0.1:
            self.timer.stop()
            self.start_btn.setChecked(False)
            self.start_btn.setText("Start")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())