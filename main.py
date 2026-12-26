import sys
from pathlib import Path
from math import sin, cos, radians
from datetime import datetime
from zoneinfo import ZoneInfo
from PyQt6 import uic
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QMessageBox,
                             QStackedWidget, QPushButton, QLineEdit, QListWidgetItem)
from PyQt6.QtCore import Qt, QTimer, QPointF, QRectF
from PyQt6.QtGui import QPainter, QPixmap, QColor, QPen
from clock_logic import Stopwatch, Countdown, format_time

BASE_DIR = Path(__file__).resolve().parent

def ui_path(filename):
    return str(BASE_DIR / "gui" / filename)


class Login(QWidget):
    def __init__(self):
        super().__init__()


        uic.loadUi(ui_path("login.ui"), self)
        self.txt_email = self.lineEdit
        self.txt_mat_khau = self.lineEdit_2
        self.txt_mat_khau.setEchoMode(QLineEdit.EchoMode.Password)


        self.btn_tiep_tuc.clicked.connect(self.check_login)
        self.btn_dang_ki.clicked.connect(self.show_register)
        self.btn_quen_mat_khau.clicked.connect(self.show_forgot)

    def check_login(self):
        email = self.txt_email.text().strip()
        password = self.txt_mat_khau.text().strip()

        if email == "":
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Warning)
            msg_box.setText("Vui lòng nhập email!")
            msg_box.exec()
            return

        if password == "mindx123":
            main_win.show()
            self.close()
        else:
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Critical)
            msg_box.setText("Mật khẩu không chính xác!")
            msg_box.exec()

    def show_register(self):
        register_win.show()
        self.close()

    def show_forgot(self):
        forgot_win.show()
        self.close()


class Register(QWidget):
    def __init__(self):
        super().__init__()


        uic.loadUi(ui_path("register.ui"), self)
        self.txt_email = self.lineEdit
        self.txt_mat_khau = self.lineEdit_2
        self.txt_mat_khau.setEchoMode(QLineEdit.EchoMode.Password)
        self.btn_quay_lai = QPushButton("Quay lại", self.widget)
        self.btn_quay_lai.setGeometry(110, 270, 361, 26)


        self.btn_tiep_tuc.clicked.connect(self.handle_register)
        self.btn_quay_lai.clicked.connect(self.show_login)

    def handle_register(self):
        email = self.txt_email.text().strip()
        password = self.txt_mat_khau.text().strip()

        if email == "":
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Warning)
            msg_box.setText("Vui lòng nhập email!")
            msg_box.exec()
            return

        if password == "mindx123":
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Information)
            msg_box.setText("Đăng ký thành công!")
            msg_box.exec()

            main_win.show()
            self.close()
        else:
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Warning)
            msg_box.setText("Mật khẩu quy định phải là: mindx123")
            msg_box.exec()

    def show_login(self):
        login_win.show()
        self.close()


class ForgotPassword(QWidget):
    def __init__(self):
        super().__init__()


        uic.loadUi(ui_path("quenmatkhau.ui"), self)
        for i in range(1, 7):
            field = getattr(self, "lineEdit" if i == 1 else f"lineEdit_{i}")
            field.setMaxLength(1)
            setattr(self, f"txt_otp_{i}", field)
        back = QPushButton("Quay lại", self.widget)
        back.setGeometry(120, 290, 361, 26)
        back.clicked.connect(self.show_login)


        self.btn_tiep_tuc.clicked.connect(self.check_otp)

    def check_otp(self):
        otp = (
            self.txt_otp_1.text().strip()
            + self.txt_otp_2.text().strip()
            + self.txt_otp_3.text().strip()
            + self.txt_otp_4.text().strip()
            + self.txt_otp_5.text().strip()
            + self.txt_otp_6.text().strip()
        )

        if otp == "710197":
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Information)
            msg_box.setText("Mã xác thực chính xác!")
            msg_box.exec()


            self.txt_otp_1.clear()
            self.txt_otp_2.clear()
            self.txt_otp_3.clear()
            self.txt_otp_4.clear()
            self.txt_otp_5.clear()
            self.txt_otp_6.clear()

            login_win.show()
            self.close()

        else:
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Critical)
            msg_box.setText("Mã OTP không đúng!")
            msg_box.exec()


    def show_login(self):
        login_win.show()
        self.close()


# Vẽ mặt đồng hồ kim bằng QPainter, không dùng ảnh chụp đồng hồ.
def make_pen(color, width):
    pen = QPen(QColor(color))
    pen.setWidthF(width)
    return pen


def draw_clock(label, current, accent):
    pix = QPixmap(label.size())
    pix.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pix)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.translate(pix.width() / 2, pix.height() / 2)
    painter.scale(pix.width() / 100, pix.height() / 100)
    painter.setPen(make_pen(accent, 3))
    painter.setBrush(QColor('#fffdf9'))
    painter.drawEllipse(QPointF(0, 0), 46, 46)

    def point(angle, length):
        angle = radians(angle)
        return QPointF(sin(angle) * length, -cos(angle) * length)

    for i in range(12):
        painter.setPen(make_pen('#795b49', 2 if i % 3 == 0 else 1.3))
        painter.drawLine(point(i * 30, 37), point(i * 30, 42))
    hour = (current.hour % 12 + current.minute / 60) * 30
    minute = (current.minute + current.second / 60) * 6
    for angle, length, width, color in [(hour, 23, 3.5, '#4b3027'),
                                         (minute, 33, 2.5, '#4b3027'),
                                         (current.second * 6, 39, 1.3, accent)]:
        pen = make_pen(color, width)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawLine(QPointF(0, 0), point(angle, length))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor('#4b3027'))
    painter.drawEllipse(QPointF(0, 0), 3, 3)
    painter.end()
    label.setPixmap(pix)


def draw_timer_ring(label, fraction):
    pix = QPixmap(label.size())
    pix.fill(Qt.GlobalColor.transparent)
    p = QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    rect = QRectF(13, 13, pix.width() - 26, pix.height() - 26)
    p.setPen(make_pen('#eee4da', 12))
    p.drawEllipse(rect)
    pen = make_pen('#b78055', 12)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    p.setPen(pen)
    if fraction > 0:
        p.drawArc(rect, 90 * 16, -round(min(1, fraction) * 360 * 16))
    p.end()
    label.setPixmap(pix)


class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(ui_path('trangchu.ui'), self)
        self.home = self.takeCentralWidget()
        # uic gắn objectName lên QMainWindow; tạo alias trên trang Home.
        for child in self.home.findChildren(QWidget):
            if child.objectName():
                setattr(self.home, child.objectName(), child)
        self.alarm = uic.loadUi(ui_path('bangkehoach.ui'))
        self.timer_page = uic.loadUi(ui_path('timer.ui'))
        self.stopwatch_page = uic.loadUi(ui_path('stopwatch.ui'))

        # Bốn màn hình cùng tồn tại; chuyển trang không làm mất thời gian đang chạy.
        self.content_stack = QStackedWidget(self)
        self.setCentralWidget(self.content_stack)
        for page in (self.home, self.alarm, self.timer_page, self.stopwatch_page):
            self.content_stack.addWidget(page)
        self.setFixedSize(820, 510)
        self.setWindowTitle('What time is it?')
        self.content_stack.setCurrentIndex(0)
        for page in (self.home, self.timer_page, self.stopwatch_page):
            for name, index in [('home', 0), ('alarm', 1), ('timer', 2), ('stopwatch', 3)]:
                getattr(page, 'btn_' + name).clicked.connect(
                    lambda checked=False, i=index: self.content_stack.setCurrentIndex(i))

        # Alarm đã được thiết kế đồng bộ 820 x 510 trong Qt Designer.
        # Chỉ kết nối nút điều hướng; không thay đổi geometry hay stylesheet.
        for name, index in [('pushButton_33', 0), ('pushButton_34', 1),
                            ('pushButton_35', 2), ('pushButton_36', 3)]:
            button = getattr(self.alarm, name)
            button.clicked.connect(
                lambda checked=False, i=index: self.content_stack.setCurrentIndex(i))

        self.stopwatch = Stopwatch()
        self.countdown = Countdown(600)
        self.recent = []
        self.zones = {'paris': ZoneInfo('Europe/Paris'),
                      'london': ZoneInfo('Europe/London'),
                      'tokyo': ZoneInfo('Asia/Tokyo')}
        h, t, s = self.home, self.timer_page, self.stopwatch_page
        h.home_alarm.clicked.connect(self.show_alarm)
        for button in (s.sw_start, h.home_stopwatch_start):
            button.clicked.connect(self.start_stopwatch)
        for button in (s.sw_pause, h.home_stopwatch_pause):
            button.clicked.connect(self.pause_stopwatch)
        for button in (s.sw_reset, h.home_stopwatch_reset):
            button.clicked.connect(self.reset_stopwatch)
        s.sw_lap.clicked.connect(self.add_lap)
        for button in (t.timer_start, h.home_timer_start):
            button.clicked.connect(self.start_countdown)
        # Home chỉ có Start và Reset theo thiết kế ban đầu.
        t.timer_pause.clicked.connect(self.pause_countdown)
        h.home_timer_reset.clicked.connect(self.reset_countdown)
        t.timer_reset.clicked.connect(self.reset_countdown)
        self.time_inputs = (t.timer_hours, t.timer_minutes, t.timer_seconds)
        for field in self.time_inputs:
            field.valueChanged.connect(self.change_duration)
        for minutes in (5, 10, 25, 30, 60):
            getattr(t, f'preset_{minutes}').clicked.connect(
                lambda checked=False, m=minutes: self.start_preset(m * 60))
        t.recent_list.itemDoubleClicked.connect(
            lambda item: self.start_preset(item.data(Qt.ItemDataRole.UserRole)))

        # QTimer cập nhật UI, monotonic mới là nguồn đo thời gian chính xác.
        self.wall_timer = QTimer(self)
        self.wall_timer.timeout.connect(self.update_clocks)
        self.wall_timer.start(1000)
        self.tick_timer = QTimer(self)
        self.tick_timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.tick_timer.timeout.connect(self.tick)
        self.tick_timer.start(20)
        self.update_clocks()
        self.update_stopwatch()
        self.update_countdown()

    def show_home(self): self.content_stack.setCurrentIndex(0)
    def show_alarm(self): self.content_stack.setCurrentIndex(1)
    def show_timer(self): self.content_stack.setCurrentIndex(2)
    def show_stopwatch(self): self.content_stack.setCurrentIndex(3)

    def update_clocks(self):
        local = datetime.now().astimezone()
        times = {'local': local, **{key: local.astimezone(zone) for key, zone in self.zones.items()}}
        colors = {'local': '#d49b60', 'paris': '#799eae', 'london': '#83a97b', 'tokyo': '#d68a83'}
        for key, current in times.items():
            draw_clock(getattr(self.home, 'face_' + key), current, colors[key])
            getattr(self.home, 'time_' + key).setText(current.strftime('%H:%M:%S'))
            getattr(self.home, 'date_' + key).setText(current.strftime('%a, %d %b %Y'))
        self.home.current_time.setText(local.strftime('%H:%M:%S'))
        self.home.current_date.setText(local.strftime('%a, %d %b %Y'))

    def tick(self):
        if self.stopwatch.running:
            self.update_stopwatch()
        if self.countdown.running:
            self.finish_if_needed()
            self.update_countdown()

    def start_stopwatch(self):
        self.stopwatch.start()
        self.update_stopwatch()

    def pause_stopwatch(self):
        self.stopwatch.pause()
        self.update_stopwatch()

    def reset_stopwatch(self):
        self.stopwatch.reset()
        self.stopwatch_page.lap_list.clear()
        self.update_lap_stats()
        self.update_stopwatch()

    def update_stopwatch(self):
        text = format_time(self.stopwatch.elapsed(), True)
        s, h = self.stopwatch_page, self.home
        s.stopwatch_time.setText(text)
        h.home_stopwatch_time.setText(text)
        running = self.stopwatch.running
        for button in (s.sw_start, h.home_stopwatch_start):
            button.setEnabled(not running)
            button.setText('Resume' if self.stopwatch.saved > 0 and not running else 'Start')
        for button in (s.sw_pause, s.sw_lap, h.home_stopwatch_pause):
            button.setEnabled(running)

    def add_lap(self):
        record = self.stopwatch.lap()
        if record is None:
            return
        lap, total = record
        self.stopwatch_page.lap_list.insertItem(0,
            f'#{len(self.stopwatch.laps):02d}   {format_time(lap, True)}   |   {format_time(total, True)}')
        self.update_lap_stats()

    def update_lap_stats(self):
        laps = [lap for lap, total in self.stopwatch.laps]
        values = (min(laps), laps[-1], sum(laps)/len(laps)) if laps else (0, 0, 0)
        for name, value in zip(('best_lap', 'last_lap', 'average_lap'), values):
            getattr(self.stopwatch_page, name).setText(format_time(value, True))

    def change_duration(self):
        hours, minutes, seconds = (field.value() for field in self.time_inputs)
        self.countdown.configure(hours * 3600 + minutes * 60 + seconds)
        self.update_countdown()

    def start_countdown(self):
        if self.countdown.start():
            self.add_recent(self.countdown.duration)
        elif self.countdown.duration == 0:
            QMessageBox.information(self, 'Timer', 'Please set a duration greater than zero.')
        self.update_countdown()

    def pause_countdown(self):
        if not self.finish_if_needed():
            self.countdown.pause()
        self.update_countdown()

    def reset_countdown(self):
        self.countdown.reset()
        self.update_countdown()

    def finish_if_needed(self):
        if self.countdown.check_finished():
            QApplication.beep()
            # Thông báo không chặn stopwatch hay vòng lặp cập nhật UI.
            self.timer_notice = QMessageBox(QMessageBox.Icon.Information,
                                           'Timer', 'Time is up!', parent=self)
            self.timer_notice.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
            self.timer_notice.open()
            return True
        return False

    def start_preset(self, seconds):
        hours, remainder = divmod(seconds, 3600)
        minutes, secs = divmod(remainder, 60)
        for field, value in zip(self.time_inputs, (hours, minutes, secs)):
            field.blockSignals(True)
            field.setValue(value)
            field.blockSignals(False)
        self.countdown.configure(seconds)
        self.start_countdown()

    def add_recent(self, seconds):
        if seconds in self.recent:
            self.recent.remove(seconds)
        self.recent.insert(0, seconds)
        self.recent = self.recent[:10]
        self.timer_page.recent_list.clear()
        for seconds in self.recent:
            item = QListWidgetItem(format_time(seconds))
            item.setData(Qt.ItemDataRole.UserRole, seconds)
            self.timer_page.recent_list.addItem(item)

    def update_countdown(self):
        c, t, h = self.countdown, self.timer_page, self.home
        remaining = c.remaining()
        text = format_time(remaining)
        t.timer_time.setText(text)
        h.home_timer_time.setText(text)
        draw_timer_ring(t.timer_ring, remaining / c.duration if c.duration else 0)
        paused = not c.running and not c.finished and remaining < c.duration
        t.timer_status.setText('Running' if c.running else 'Finished' if c.finished else 'Paused' if paused else 'Ready')
        for button in (t.timer_start, h.home_timer_start):
            button.setEnabled(not c.running)
            button.setText('Resume' if paused else 'Start')
        t.timer_pause.setEnabled(c.running)
        for field in self.time_inputs:
            field.setEnabled(not c.running)
        for minutes in (5, 10, 25, 30, 60):
            getattr(t, f'preset_{minutes}').setEnabled(not c.running)
        t.recent_list.setEnabled(not c.running)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    login_win = Login()
    register_win = Register()
    forgot_win = ForgotPassword()
    main_win = Main()
    login_win.show()
    sys.exit(app.exec())
