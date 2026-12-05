import os
import sys
import sqlite3

import hashlib
import re

from PyQt6.QtCore import Qt, QEvent, QTimer, QDate, QSize, QPropertyAnimation, QEasingCurve, QRectF
from PyQt6.QtGui import (
    QColor, QFont, QIcon, QPainter, QPixmap, QAction, QIntValidator,
    QPen, QPainterPath, QBrush
)
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QMainWindow,
    QGraphicsDropShadowEffect, QLineEdit, QComboBox, QHBoxLayout, QScrollArea,
    QMessageBox, QGridLayout, QTextEdit, QFileDialog, QGraphicsOpacityEffect
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BG_PATH = os.path.join(BASE_DIR, "pozabackground.jpeg").replace("\\", "/")
AVATARS_DIR = os.path.join(BASE_DIR, "avatars")
LOGO_PATH = os.path.join(BASE_DIR, "logo.png")


def init_db():
    os.makedirs(AVATARS_DIR, exist_ok=True)
    conn = sqlite3.connect("fitlog.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT,
            age INTEGER,
            email TEXT UNIQUE,
            password TEXT,
            height INTEGER,
            weight INTEGER,
            goal TEXT,
            is_athlete TEXT,
            avatar_path TEXT,
            bio TEXT
        )
    ''')
    cursor.execute("PRAGMA table_info(users)")
    coloane_existente = {row[1] for row in cursor.fetchall()}
    if "avatar_path" not in coloane_existente:
        cursor.execute("ALTER TABLE users ADD COLUMN avatar_path TEXT")
    if "bio" not in coloane_existente:
        cursor.execute("ALTER TABLE users ADD COLUMN bio TEXT")

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            workout_date TEXT UNIQUE,
            workout_type TEXT DEFAULT 'Workout',
            done INTEGER DEFAULT 1
        )
    ''')
    cursor.execute("PRAGMA table_info(workouts)")
    coloane_workouts = {row[1] for row in cursor.fetchall()}
    if "workout_type" not in coloane_workouts:
        cursor.execute("ALTER TABLE workouts ADD COLUMN workout_type TEXT DEFAULT 'Workout'")

    conn.commit()
    conn.close()


def salveaza_antrenament_detaliat(data_str, workout_type="Workout", activ=True):
    conn = sqlite3.connect("fitlog.db")
    cursor = conn.cursor()
    if activ:
        cursor.execute(
            """
            INSERT INTO workouts (workout_date, workout_type, done)
            VALUES (?, ?, 1)
            ON CONFLICT(workout_date) DO UPDATE SET
                workout_type = excluded.workout_type,
                done = 1
            """,
            (data_str, workout_type or "Workout")
        )
    else:
        cursor.execute("DELETE FROM workouts WHERE workout_date = ?", (data_str,))
    conn.commit()
    conn.close()


def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None


class SplashScreen(QWidget):
    def __init__(self, on_finished=None):
        super().__init__(None, Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.on_finished = on_finished
        self.setFixedSize(380, 720)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        self.setStyleSheet("background-color: #F9A8D4;")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.addStretch()

        self.badge = QLabel()
        self.badge.setFixedSize(176, 176)
        self.badge.setPixmap(self._build_fitlog_badge(176))
        layout.addWidget(self.badge, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addStretch()

        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.opacity_effect.setOpacity(1.0)
        self.setGraphicsEffect(self.opacity_effect)

        QTimer.singleShot(400, self.start_fade_out)

    def _draw_dumbbell(self, painter: QPainter, cx: float, cy: float, angle: float, scale: float):
        painter.save()
        painter.translate(cx, cy)
        painter.rotate(angle)
        painter.scale(scale, scale)

        dumbbell_color = QColor("#E282B8")
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(dumbbell_color))

        # Bara centrală
        painter.drawRoundedRect(QRectF(-34, -4, 68, 8), 4, 4)

        # Greutăți interioare
        for x_pos in (-22, 14):
            painter.drawRoundedRect(QRectF(x_pos, -15, 8, 30), 3.5, 3.5)

        # Greutăți exterioare
        for x_pos in (-32, 24):
            painter.drawRoundedRect(QRectF(x_pos, -11, 7, 22), 3, 3)

        painter.restore()

    def _build_fitlog_badge(self, size: int) -> QPixmap:
        pm = QPixmap(size, size)
        pm.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pm)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)

        # Chenar pătrat rotunjit cu fundal roz cald
        rect = QRectF(6, 6, size - 12, size - 12)
        path = QPainterPath()
        path.addRoundedRect(rect, 22, 22)

        painter.fillPath(path, QBrush(QColor("#F9A8D4")))
        painter.setPen(QPen(QColor("#1A1A1A"), 2.2))
        painter.drawPath(path)

        # Două gantere încrucișate ca în model
        painter.setClipPath(path)
        self._draw_dumbbell(painter, size * 0.52, size * 0.44, -34, 1.15)
        self._draw_dumbbell(painter, size * 0.48, size * 0.52, 34, 1.15)
        painter.setClipping(False)

        # Textul "Fitlog" pe mijloc
        font = QFont("Segoe Script", 30)
        if not font.exactMatch():
            font = QFont("Brush Script MT", 32)
        if not font.exactMatch():
            font = QFont("Segoe UI", 28)
        font.setBold(True)
        font.setItalic(True)
        painter.setFont(font)

        text_rect = QRectF(10, size * 0.34, size - 20, 62)

        # Contur fin alb pentru lizibilitate peste gantere
        painter.setPen(QPen(QColor("#FFF0F7"), 3))
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            painter.drawText(text_rect.translated(dx, dy), Qt.AlignmentFlag.AlignCenter, "Fitlog")

        painter.setPen(QColor("#FFFFFF"))
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, "Fitlog")

        painter.end()
        return pm

    def start_fade_out(self):
        self.anim = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.anim.setDuration(150)
        self.anim.setStartValue(1.0)
        self.anim.setEndValue(0.0)
        self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.anim.finished.connect(self._finish)
        self.anim.start()

    def _finish(self):
        if callable(self.on_finished):
            self.on_finished()
        self.close()


class Upperbody(QMainWindow):
    def __init__(self, fereastra_upper=None, current_user_email=None):
        super().__init__()
        self.fereastra_upper = fereastra_upper
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - UpperBody')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Titlul = QLabel("Upper Body")
        Titlul.setStyleSheet("color: white; font-size: 40px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(Titlul, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(40)

        Chest = QPushButton("Chest")
        Chest.setFixedHeight(50)
        Chest.setFixedWidth(200)
        Chest.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Chest.setGraphicsEffect(shadow)
        layout.addWidget(Chest, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        Arms = QPushButton("Arms")
        Arms.setFixedHeight(50)
        Arms.setFixedWidth(200)
        Arms.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Arms.setGraphicsEffect(shadow)
        layout.addWidget(Arms, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Shoulders = QPushButton("Shoulders")
        Shoulders.setFixedHeight(50)
        Shoulders.setFixedWidth(200)
        Shoulders.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Shoulders.setGraphicsEffect(shadow)
        layout.addWidget(Shoulders, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Back = QPushButton("Back")
        Back.setFixedHeight(50)
        Back.setFixedWidth(200)
        Back.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Back.setGraphicsEffect(shadow)
        layout.addWidget(Back, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_upper:
            self.fereastra_upper.show()
            self.close()


class Lowerbody(QMainWindow):
    def __init__(self, fereastra_lower=None, current_user_email=None):
        super().__init__()
        self.fereastra_lower = fereastra_lower
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - LowerBody')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Titlul = QLabel("Lower Body")
        Titlul.setStyleSheet("color: white; font-size: 40px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(Titlul, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(40)
        Glutes = QPushButton("Glutes")
        Glutes.setFixedHeight(50)
        Glutes.setFixedWidth(200)
        Glutes.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Glutes.setGraphicsEffect(shadow)
        layout.addWidget(Glutes, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        Legs = QPushButton("Legs")
        Legs.setFixedHeight(50)
        Legs.setFixedWidth(200)
        Legs.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Legs.setGraphicsEffect(shadow)
        layout.addWidget(Legs, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_lower:
            self.fereastra_lower.show()
            self.close()


class sport(QMainWindow):
    def __init__(self, fereastra_sport=None, current_user_email=None):
        super().__init__()
        self.fereastra_sport = fereastra_sport
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Sport')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Question = QLabel("What would you like to do today?")
        Question.setStyleSheet("color: white; font-size: 32px; font-weight: bold; font-family: Segoe UI;")
        Question.setAlignment(Qt.AlignmentFlag.AlignCenter)
        Question.setWordWrap(True)
        layout.addWidget(Question)
        layout.addSpacing(40)
        UpperBody = QPushButton("UpperBody")
        UpperBody.setFixedHeight(50)
        UpperBody.setFixedWidth(200)
        UpperBody.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        UpperBody.setGraphicsEffect(shadow)
        layout.addWidget(UpperBody, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)

        LowerBody = QPushButton("LowerBody")
        LowerBody.setFixedHeight(50)
        LowerBody.setFixedWidth(200)
        LowerBody.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        LowerBody.setGraphicsEffect(shadow)
        layout.addWidget(LowerBody, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Core = QPushButton("Core")
        Core.setFixedHeight(50)
        Core.setFixedWidth(200)
        Core.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Core.setGraphicsEffect(shadow)
        layout.addWidget(Core, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        Cardio = QPushButton("Cardio")
        Cardio.setFixedHeight(50)
        Cardio.setFixedWidth(200)
        Cardio.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Cardio.setGraphicsEffect(shadow)
        layout.addWidget(Cardio, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        layout.addStretch()
        UpperBody.clicked.connect(self.paginaupper)
        LowerBody.clicked.connect(self.paginalower)
        self.setCentralWidget(widgetprincipal)

    def paginaupper(self):
        self.fereastranoua = Upperbody(fereastra_upper=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def paginalower(self):
        self.fereastranoua = Lowerbody(fereastra_lower=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_sport:
            self.fereastra_sport.show()
            self.close()


class food(QMainWindow):
    def __init__(self, fereastra_food=None, current_user_email=None):
        super().__init__()
        self.fereastra_food = fereastra_food
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Food')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(50)
        Question = QLabel("What part of the day is it?")
        Question.setStyleSheet("color: white; font-size: 32px; font-weight: bold; font-family: Segoe UI;")
        Question.setAlignment(Qt.AlignmentFlag.AlignCenter)
        Question.setWordWrap(True)
        layout.addWidget(Question)
        layout.addSpacing(40)
        Breakfast = QPushButton("Breakfast")
        Breakfast.setFixedHeight(50)
        Breakfast.setFixedWidth(200)
        Breakfast.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Breakfast.setGraphicsEffect(shadow)
        layout.addWidget(Breakfast, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(20)
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_food:
            self.fereastra_food.show()
            self.close()


class PaginaCalendar(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Calendar')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        azi = QDate.currentDate()
        self.current_year = azi.year()
        self.current_month = azi.month()
        self.selected_date = azi
        self.workout_dates = self.incarca_antrenamente()

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 40, 25, 45)
        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(14)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel("Calendar")
        titlu.setStyleSheet(
            "color: white; font-size: 26px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        calendar_card = QWidget()
        calendar_card.setObjectName("calendar_card")
        calendar_card.setStyleSheet(
            "#calendar_card {"
            "background-color: #EDEDED;"
            "border-radius: 18px;"
            "}"
        )
        layout_cal = QVBoxLayout(calendar_card)
        layout_cal.setContentsMargins(12, 14, 12, 16)
        layout_cal.setSpacing(10)

        header_cal = QHBoxLayout()
        btn_prev_month = QPushButton("←")
        btn_prev_month.setFixedSize(32, 28)
        btn_prev_month.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_prev_month.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_prev_month.clicked.connect(self.luna_anterioara)

        self.lbl_luna = QLabel("")
        self.lbl_luna.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_luna.setStyleSheet(
            "color: #444444; font-size: 18px; font-weight: bold; font-family: Segoe UI;"
        )

        btn_next_month = QPushButton("→")
        btn_next_month.setFixedSize(32, 28)
        btn_next_month.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_next_month.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_next_month.clicked.connect(self.luna_urmatoare)

        header_cal.addStretch()
        header_cal.addWidget(btn_prev_month)
        header_cal.addSpacing(12)
        header_cal.addWidget(self.lbl_luna)
        header_cal.addSpacing(12)
        header_cal.addWidget(btn_next_month)
        header_cal.addStretch()
        layout_cal.addLayout(header_cal)

        grid_zile = QGridLayout()
        grid_zile.setHorizontalSpacing(4)
        grid_zile.setVerticalSpacing(6)

        nume_zile = ["Mon", "Tues", "Wed", "Thr", "Fri", "Sat", "Sun"]
        for col in range(7):
            lbl_zi = QLabel(nume_zile[col])
            lbl_zi.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_zi.setStyleSheet(
                "color: #555555; font-size: 11px; font-weight: bold; font-family: Segoe UI;"
            )
            grid_zile.addWidget(lbl_zi, 0, col, alignment=Qt.AlignmentFlag.AlignCenter)

        self.celule_zile = []
        for row in range(6):
            for col in range(7):
                celula = QWidget()
                celula.setFixedSize(40, 44)
                celula_layout = QVBoxLayout(celula)
                celula_layout.setContentsMargins(0, 0, 0, 0)
                celula_layout.setSpacing(2)

                btn_zi = QPushButton("")
                btn_zi.setFixedSize(34, 32)
                btn_zi.setCursor(Qt.CursorShape.PointingHandCursor)
                btn_zi.clicked.connect(self.selecteaza_zi)

                bulina = QLabel()
                bulina.setFixedSize(6, 6)
                bulina.setStyleSheet(
                    "background-color: #FF5CA8;"
                    "border-radius: 3px;"
                )
                bulina.hide()

                celula_layout.addWidget(btn_zi, alignment=Qt.AlignmentFlag.AlignHCenter)
                celula_layout.addWidget(bulina, alignment=Qt.AlignmentFlag.AlignHCenter)

                grid_zile.addWidget(celula, row + 1, col, alignment=Qt.AlignmentFlag.AlignCenter)
                self.celule_zile.append({
                    "widget": celula,
                    "btn": btn_zi,
                    "bulina": bulina,
                    "data": None
                })

        layout_cal.addLayout(grid_zile)
        layout.addWidget(calendar_card)

        action_card = QWidget()
        action_card.setObjectName("action_card")
        action_card.setStyleSheet(
            "#action_card {"
            "background-color: #EDEDED;"
            "border-radius: 18px;"
            "}"
        )
        layout_act = QVBoxLayout(action_card)
        layout_act.setContentsMargins(16, 14, 16, 16)
        layout_act.setSpacing(10)

        self.lbl_data_selectata = QLabel("")
        self.lbl_data_selectata.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_data_selectata.setStyleSheet(
            "color: #333333; font-size: 16px; font-weight: bold; font-family: Segoe UI;"
        )

        self.btn_marcheaza_antrenament = QPushButton("Mark workout done")
        self.btn_marcheaza_antrenament.setFixedHeight(42)
        self.btn_marcheaza_antrenament.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_marcheaza_antrenament.clicked.connect(self.comuta_antrenament)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 4)
        shadow.setColor(QColor(85, 85, 85))
        self.btn_marcheaza_antrenament.setGraphicsEffect(shadow)

        layout_act.addWidget(self.lbl_data_selectata)
        layout_act.addWidget(self.btn_marcheaza_antrenament)
        layout.addWidget(action_card)

        layout.addStretch()
        self.setCentralWidget(widgetprincipal)
        self.actualizeaza_calendar()

    def incarca_antrenamente(self):
        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT workout_date FROM workouts WHERE done = 1")
        rows = cursor.fetchall()
        conn.close()
        return {r[0] for r in rows}

    def salveaza_antrenament(self, data_str, activ):
        salveaza_antrenament_detaliat(data_str, workout_type="Workout", activ=activ)

    def actualizeaza_calendar(self):
        azi = QDate.currentDate()
        prima_zi_luna = QDate(self.current_year, self.current_month, 1)
        self.lbl_luna.setText(prima_zi_luna.toString("MMMM yyyy"))

        offset_start = prima_zi_luna.dayOfWeek() - 1
        zile_in_luna = prima_zi_luna.daysInMonth()

        for idx, celula_info in enumerate(self.celule_zile):
            btn = celula_info["btn"]
            bulina = celula_info["bulina"]
            zi_numar = idx - offset_start + 1

            if 1 <= zi_numar <= zile_in_luna:
                data_curenta = QDate(self.current_year, self.current_month, zi_numar)
                celula_info["data"] = data_curenta
                btn.setText(f"{zi_numar:02d}")
                btn.setEnabled(True)

                data_iso = data_curenta.toString(Qt.DateFormat.ISODate)
                are_antrenament = data_iso in self.workout_dates
                bulina.setVisible(are_antrenament)

                if data_curenta == self.selected_date:
                    btn.setStyleSheet(
                        "QPushButton {"
                        "background-color: #F26B6B;"
                        "color: white;"
                        "border: none;"
                        "border-radius: 8px;"
                        "font-size: 14px;"
                        "font-weight: bold;"
                        "font-family: Segoe UI;"
                        "}"
                    )
                elif data_curenta == azi:
                    btn.setStyleSheet(
                        "QPushButton {"
                        "background-color: transparent;"
                        "color: #F26B6B;"
                        "border: 1px solid #F26B6B;"
                        "border-radius: 8px;"
                        "font-size: 14px;"
                        "font-weight: bold;"
                        "font-family: Segoe UI;"
                        "}"
                    )
                else:
                    btn.setStyleSheet(
                        "QPushButton {"
                        "background-color: transparent;"
                        "color: #666666;"
                        "border: none;"
                        "border-radius: 8px;"
                        "font-size: 14px;"
                        "font-weight: bold;"
                        "font-family: Segoe UI;"
                        "}"
                        "QPushButton:hover {"
                        "background-color: #DFDFDF;"
                        "}"
                    )
            else:
                celula_info["data"] = None
                btn.setText("")
                btn.setEnabled(False)
                btn.setStyleSheet("background: transparent; border: none;")
                bulina.hide()

        self.actualizeaza_panou_actiune()

    def actualizeaza_panou_actiune(self):
        data_iso = self.selected_date.toString(Qt.DateFormat.ISODate)
        este_marcat = data_iso in self.workout_dates
        self.lbl_data_selectata.setText(self.selected_date.toString("dddd, dd MMM yyyy"))

        if este_marcat:
            self.btn_marcheaza_antrenament.setText("Workout done ✓")
            self.btn_marcheaza_antrenament.setStyleSheet(
                "QPushButton {"
                "color: white;"
                "background-color: #FF5CA8;"
                "border: none;"
                "border-radius: 20px;"
                "font-size: 15px;"
                "font-family: Segoe UI;"
                "font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "background-color: #E04890;"
                "}"
            )
        else:
            self.btn_marcheaza_antrenament.setText("Mark workout done")
            self.btn_marcheaza_antrenament.setStyleSheet(
                "QPushButton {"
                "color: white;"
                "background-color: black;"
                "border: none;"
                "border-radius: 20px;"
                "font-size: 15px;"
                "font-family: Segoe UI;"
                "font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "background-color: #2B2B2B;"
                "}"
            )

    def selecteaza_zi(self):
        buton_apasat = self.sender()
        for celula_info in self.celule_zile:
            if celula_info["btn"] is buton_apasat and celula_info["data"] is not None:
                self.selected_date = celula_info["data"]
                self.actualizeaza_calendar()
                break

    def comuta_antrenament(self):
        data_iso = self.selected_date.toString(Qt.DateFormat.ISODate)
        if data_iso in self.workout_dates:
            self.workout_dates.remove(data_iso)
            self.salveaza_antrenament(data_iso, False)
        else:
            self.workout_dates.add(data_iso)
            self.salveaza_antrenament(data_iso, True)
        self.actualizeaza_calendar()

    def luna_anterioara(self):
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.actualizeaza_calendar()

    def luna_urmatoare(self):
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.actualizeaza_calendar()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaProgres(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Progress')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 25, 35, 35)

        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(12)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel("Progress")
        titlu.setStyleSheet(
            "color: white; font-size: 26px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        summary_card = QWidget()
        summary_card.setObjectName("summary_card")
        summary_card.setStyleSheet(
            "#summary_card {"
            "background-color: #EDEDED;"
            "border-radius: 16px;"
            "}"
        )
        summary_layout = QHBoxLayout(summary_card)
        summary_layout.setContentsMargins(14, 12, 14, 12)
        summary_layout.setSpacing(10)

        self.lbl_total_antrenamente = QLabel("0 workouts")
        self.lbl_total_antrenamente.setStyleSheet(
            "color: #222222; font-size: 16px; font-weight: bold; font-family: Segoe UI;"
        )

        self.lbl_total_saptamani = QLabel("0 weeks")
        self.lbl_total_saptamani.setStyleSheet(
            "color: #FF5CA8; font-size: 15px; font-weight: bold; font-family: Segoe UI;"
        )

        summary_layout.addWidget(self.lbl_total_antrenamente)
        summary_layout.addStretch()
        summary_layout.addWidget(self.lbl_total_saptamani)
        layout.addWidget(summary_card)

        self.list_container = QWidget()
        self.list_container.setStyleSheet("background: transparent;")
        self.list_layout = QVBoxLayout(self.list_container)
        self.list_layout.setContentsMargins(0, 0, 0, 0)
        self.list_layout.setSpacing(12)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.list_container)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: none;
                background: rgba(255, 255, 255, 0.15);
                width: 4px;
                margin: 0px;
                border-radius: 2px;
            }
            QScrollBar::handle:vertical {
                background: rgba(255, 255, 255, 0.65);
                min-height: 30px;
                border-radius: 2px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        layout.addWidget(scroll)
        self.setCentralWidget(widgetprincipal)

        self.incarca_progres()

    def showEvent(self, event):
        super().showEvent(event)
        self.incarca_progres()

    def incarca_progres(self):
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT workout_date, COALESCE(workout_type, 'Workout') FROM workouts WHERE done = 1 ORDER BY workout_date DESC"
        )
        rows = cursor.fetchall()
        conn.close()

        saptamani = {}
        valide = 0

        for data_str, tip_antrenament in rows:
            qdate = QDate.fromString(data_str, Qt.DateFormat.ISODate)
            if not qdate.isValid():
                continue
            valide += 1
            luni = qdate.addDays(-(qdate.dayOfWeek() - 1))
            cheie_sapt = luni.toString(Qt.DateFormat.ISODate)
            duminica = luni.addDays(6)

            if cheie_sapt not in saptamani:
                saptamani[cheie_sapt] = {
                    "luni": luni,
                    "titlu": f"{luni.toString('dd MMM')} - {duminica.toString('dd MMM yyyy')}",
                    "zile": []
                }

            saptamani[cheie_sapt]["zile"].append({
                "qdate": qdate,
                "zi_text": qdate.toString("dddd, dd MMM"),
                "activitate": tip_antrenament or "Workout"
            })

        self.lbl_total_antrenamente.setText(
            f"{valide} {'workout' if valide == 1 else 'workouts'}"
        )
        self.lbl_total_saptamani.setText(
            f"{len(saptamani)} {'week' if len(saptamani) == 1 else 'weeks'}"
        )

        if not saptamani:
            empty_card = QWidget()
            empty_card.setObjectName("empty_card")
            empty_card.setStyleSheet(
                "#empty_card {"
                "background-color: white;"
                "border: 1px solid black;"
                "border-radius: 14px;"
                "}"
            )
            empty_layout = QVBoxLayout(empty_card)
            empty_layout.setContentsMargins(16, 20, 16, 20)
            lbl_empty = QLabel("No workouts marked yet.\nMark a day in Calendar to see your weekly progress here.")
            lbl_empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_empty.setWordWrap(True)
            lbl_empty.setStyleSheet(
                "color: #444444; font-size: 14px; font-weight: bold; font-family: Segoe UI;"
            )
            empty_layout.addWidget(lbl_empty)
            self.list_layout.addWidget(empty_card)
            self.list_layout.addStretch()
            return

        saptamani_ordonate = sorted(
            saptamani.values(),
            key=lambda s: s["luni"].toString(Qt.DateFormat.ISODate),
            reverse=True
        )

        for sapt in saptamani_ordonate:
            week_card = QWidget()
            week_card.setObjectName("week_card")
            week_card.setStyleSheet(
                "#week_card {"
                "background-color: white;"
                "border: 1px solid black;"
                "border-radius: 14px;"
                "}"
            )
            week_layout = QVBoxLayout(week_card)
            week_layout.setContentsMargins(14, 12, 14, 14)
            week_layout.setSpacing(8)

            header_week = QHBoxLayout()
            lbl_week = QLabel(sapt["titlu"])
            lbl_week.setStyleSheet(
                "color: black; font-size: 15px; font-weight: bold; font-family: Segoe UI;"
            )
            count_zile = len(sapt["zile"])
            lbl_count = QLabel(f"{count_zile} {'day' if count_zile == 1 else 'days'}")
            lbl_count.setStyleSheet(
                "color: #FF5CA8; font-size: 13px; font-weight: bold; font-family: Segoe UI;"
            )
            header_week.addWidget(lbl_week)
            header_week.addStretch()
            header_week.addWidget(lbl_count)
            week_layout.addLayout(header_week)

            zile_ordonate = sorted(
                sapt["zile"],
                key=lambda z: z["qdate"].toString(Qt.DateFormat.ISODate),
                reverse=True
            )

            for zi_item in zile_ordonate:
                row_widget = QWidget()
                row_widget.setStyleSheet(
                    "background-color: #F6F6F6;"
                    "border-radius: 10px;"
                )
                row_layout = QHBoxLayout(row_widget)
                row_layout.setContentsMargins(10, 8, 10, 8)
                row_layout.setSpacing(8)

                lbl_zi = QLabel(f"✓ {zi_item['zi_text']}")
                lbl_zi.setStyleSheet(
                    "color: #222222; font-size: 13px; font-weight: bold; font-family: Segoe UI;"
                )

                lbl_tip = QLabel(zi_item["activitate"])
                lbl_tip.setStyleSheet(
                    "color: white;"
                    "background-color: black;"
                    "border-radius: 8px;"
                    "padding: 3px 8px;"
                    "font-size: 12px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                )

                row_layout.addWidget(lbl_zi)
                row_layout.addStretch()
                row_layout.addWidget(lbl_tip)
                week_layout.addWidget(row_widget)

            self.list_layout.addWidget(week_card)

        self.list_layout.addStretch()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaPoliticaAjutor(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Help')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        layout.addLayout(header_layout)
        layout.addSpacing(35)

        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        layoutcard.setContentsMargins(18, 20, 18, 20)

        titlu_help = QLabel("How can we help you?")
        titlu_help.setStyleSheet(
            "color: black;"
            "font-size: 24px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        titlu_help.setAlignment(Qt.AlignmentFlag.AlignCenter)
        titlu_help.setWordWrap(True)

        lbl_email = QLabel("Email:")
        lbl_email.setStyleSheet(
            "color: black;"
            "font-size: 20px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )

        self.email_help_text = QLineEdit()
        self.email_help_text.setPlaceholderText("Write your email")
        if self.current_user_email:
            self.email_help_text.setText(self.current_user_email)
        self.email_help_text.setFixedHeight(40)
        self.email_help_text.setStyleSheet(
            "QLineEdit{"
            "color: black;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "padding: 0 15px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border: 1px solid pink;"
            "}"
        )

        lbl_problem = QLabel("Your problem:")
        lbl_problem.setStyleSheet(
            "color: black;"
            "font-size: 20px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )

        self.problem_help_text = QTextEdit()
        self.problem_help_text.setPlaceholderText("Write your problem")
        self.problem_help_text.setFixedHeight(130)
        self.problem_help_text.setStyleSheet(
            "QTextEdit{"
            "color: black;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 15px;"
            "padding: 10px 14px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QTextEdit:focus{"
            "border: 1px solid pink;"
            "}"
        )

        btn_send = QPushButton("Send")
        btn_send.setFixedHeight(40)
        btn_send.setFixedWidth(150)
        btn_send.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_send.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 18px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "background-color: #2B2B2B;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        btn_send.setGraphicsEffect(shadow)
        btn_send.clicked.connect(self.trimite_ajutor)

        layoutcard.addWidget(titlu_help)
        layoutcard.addSpacing(18)
        layoutcard.addWidget(lbl_email)
        layoutcard.addWidget(self.email_help_text)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(lbl_problem)
        layoutcard.addWidget(self.problem_help_text)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(btn_send, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addWidget(card)
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def trimite_ajutor(self):
        email_curat = self.email_help_text.text().strip()
        problema_curata = self.problem_help_text.toPlainText().strip()

        if email_curat == "" or problema_curata == "":
            QMessageBox.warning(self, "Error", "Please fill in both your email and your problem!")
            return

        if not is_valid_email(email_curat):
            QMessageBox.warning(self, "Error", "Please enter a valid email address!")
            return

        QMessageBox.information(self, "Sent", "Your message has been sent!")
        self.email_help_text.clear()
        self.problem_help_text.clear()

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaCont(QMainWindow):
    def __init__(self, fereastra_inapoi=None, current_user_email=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.current_user_email = current_user_email
        self.selected_avatar_path = None
        self.user_id = None

        self.setWindowTitle('Fitlog - Account')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 10, 35, 35)

        layout = QVBoxLayout(widgetprincipal)
        layout.setSpacing(10)

        header_layout = QHBoxLayout()
        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)

        titlu = QLabel("Account")
        titlu.setStyleSheet(
            "color: white; font-size: 26px; font-weight: bold; font-family: Segoe UI;"
        )

        header_layout.addWidget(btn_back)
        header_layout.addStretch()
        header_layout.addWidget(titlu)
        header_layout.addStretch()
        header_layout.addSpacing(40)
        layout.addLayout(header_layout)

        card = QWidget()
        card.setObjectName("card")
        card.setStyleSheet(
            "#card {"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 14px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        layoutcard.setContentsMargins(16, 16, 16, 18)
        layoutcard.setSpacing(10)

        avatar_row = QHBoxLayout()
        avatar_row.setSpacing(14)

        self.lbl_avatar = QLabel()
        self.lbl_avatar.setFixedSize(84, 84)
        self.lbl_avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar_row.addWidget(self.lbl_avatar)

        avatar_actions = QVBoxLayout()
        avatar_actions.setSpacing(6)

        self.lbl_nume_header = QLabel("User")
        self.lbl_nume_header.setStyleSheet(
            "color: black; font-size: 20px; font-weight: bold; font-family: Segoe UI;"
        )
        self.lbl_nume_header.setWordWrap(True)

        self.lbl_email_header = QLabel("")
        self.lbl_email_header.setStyleSheet(
            "color: #555555; font-size: 13px; font-weight: bold; font-family: Segoe UI;"
        )
        self.lbl_email_header.setWordWrap(True)

        btn_photo = QPushButton("Choose Photo")
        btn_photo.setFixedHeight(32)
        btn_photo.setFixedWidth(130)
        btn_photo.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_photo.setStyleSheet(
            "QPushButton {"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 16px;"
            "font-size: 13px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "}"
            "QPushButton:hover {"
            "background-color: #2B2B2B;"
            "}"
        )
        btn_photo.clicked.connect(self.alege_poza)

        avatar_actions.addWidget(self.lbl_nume_header)
        avatar_actions.addWidget(self.lbl_email_header)
        avatar_actions.addWidget(btn_photo)
        avatar_row.addLayout(avatar_actions)
        layoutcard.addLayout(avatar_row)

        lbl_bio = QLabel("Description:")
        lbl_bio.setStyleSheet(
            "color: black; font-size: 17px; font-weight: bold; font-family: Segoe UI;"
        )
        layoutcard.addWidget(lbl_bio)

        self.bio_text = QTextEdit()
        self.bio_text.setPlaceholderText("Write something about yourself...")
        self.bio_text.setFixedHeight(75)
        self.bio_text.setStyleSheet(
            "QTextEdit {"
            "color: black;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 12px;"
            "padding: 8px 12px;"
            "font-size: 14px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QTextEdit:focus {"
            "border: 1px solid pink;"
            "}"
        )
        layoutcard.addWidget(self.bio_text)

        lbl_info = QLabel("Sign-in Details:")
        lbl_info.setStyleSheet(
            "color: black; font-size: 17px; font-weight: bold; font-family: Segoe UI;"
        )
        layoutcard.addWidget(lbl_info)

        info_box = QWidget()
        info_box.setObjectName("info_box")
        info_box.setStyleSheet(
            "#info_box {"
            "background-color: #F6F6F6;"
            "border: 1px solid #D5D5D5;"
            "border-radius: 12px;"
            "}"
        )
        info_layout = QGridLayout(info_box)
        info_layout.setContentsMargins(12, 10, 12, 10)
        info_layout.setVerticalSpacing(8)
        info_layout.setHorizontalSpacing(10)

        self.val_fullname = QLabel("-")
        self.val_age = QLabel("-")
        self.val_email = QLabel("-")
        self.val_height = QLabel("-")
        self.val_weight = QLabel("-")
        self.val_goal = QLabel("-")
        self.val_athlete = QLabel("-")

        campuri = [
            ("Full Name:", self.val_fullname),
            ("Age:", self.val_age),
            ("Email:", self.val_email),
            ("Height:", self.val_height),
            ("Weight:", self.val_weight),
            ("Goal:", self.val_goal),
            ("Athlete:", self.val_athlete),
        ]

        stil_cheie = "color: #444444; font-size: 14px; font-weight: bold; font-family: Segoe UI;"
        stil_valoare = "color: black; font-size: 14px; font-weight: bold; font-family: Segoe UI;"

        for idx, (eticheta, widget_val) in enumerate(campuri):
            lbl_cheie = QLabel(eticheta)
            lbl_cheie.setStyleSheet(stil_cheie)
            widget_val.setStyleSheet(stil_valoare)
            widget_val.setWordWrap(True)
            info_layout.addWidget(lbl_cheie, idx, 0, alignment=Qt.AlignmentFlag.AlignTop)
            info_layout.addWidget(widget_val, idx, 1, alignment=Qt.AlignmentFlag.AlignTop)

        layoutcard.addWidget(info_box)

        btn_save = QPushButton("Save Profile")
        btn_save.setFixedHeight(40)
        btn_save.setFixedWidth(165)
        btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_save.setStyleSheet(
            "QPushButton {"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 16px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
            "}"
            "QPushButton:hover {"
            "background-color: #2B2B2B;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        btn_save.setGraphicsEffect(shadow)
        btn_save.clicked.connect(self.salveaza_profil)

        layoutcard.addSpacing(6)
        layoutcard.addWidget(btn_save, alignment=Qt.AlignmentFlag.AlignHCenter)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                border: none;
                background: rgba(0, 0, 0, 0.05);
                width: 4px;
                margin: 0px;
                border-radius: 2px;
            }
            QScrollBar::handle:vertical {
                background: rgba(0, 0, 0, 0.35);
                min-height: 30px;
                border-radius: 2px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        layout.addWidget(scroll)
        self.setCentralWidget(widgetprincipal)

        self.incarca_date_utilizator()

    def incarca_date_utilizator(self):
        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()

        if self.current_user_email:
            cursor.execute('''
                SELECT id, fullname, age, email, height, weight, goal, is_athlete, avatar_path, bio
                FROM users WHERE email = ?
            ''', (self.current_user_email,))
        else:
            cursor.execute('''
                SELECT id, fullname, age, email, height, weight, goal, is_athlete, avatar_path, bio
                FROM users ORDER BY id DESC LIMIT 1
            ''')

        row = cursor.fetchone()
        conn.close()

        if row:
            (
                self.user_id,
                fullname,
                age,
                email,
                height,
                weight,
                goal,
                is_athlete,
                avatar_path,
                bio,
            ) = row
            self.current_user_email = email
            self.selected_avatar_path = avatar_path

            self.lbl_nume_header.setText(fullname or "User")
            self.lbl_email_header.setText(email or "")
            self.bio_text.setPlainText(bio or "")

            self.val_fullname.setText(fullname or "-")
            self.val_age.setText(f"{age} years" if age is not None else "-")
            self.val_email.setText(email or "-")
            self.val_height.setText(f"{height} cm" if height is not None else "-")
            self.val_weight.setText(f"{weight} kg" if weight is not None else "-")
            self.val_goal.setText(goal or "-")
            self.val_athlete.setText(is_athlete or "-")
        else:
            self.lbl_nume_header.setText("No account found")
            self.lbl_email_header.setText("Sign in or log in first")

        self.afiseaza_avatar(self.selected_avatar_path)

    def afiseaza_avatar(self, cale_poza):
        dimensiune = 84
        canvas = QPixmap(dimensiune, dimensiune)
        canvas.fill(Qt.GlobalColor.transparent)

        painter = QPainter(canvas)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        path = QPainterPath()
        path.addEllipse(2, 2, dimensiune - 4, dimensiune - 4)
        painter.setClipPath(path)

        if cale_poza and os.path.exists(cale_poza):
            sursa = QPixmap(cale_poza)
            if not sursa.isNull():
                scalata = sursa.scaled(
                    dimensiune,
                    dimensiune,
                    Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                    Qt.TransformationMode.SmoothTransformation
                )
                x = (dimensiune - scalata.width()) // 2
                y = (dimensiune - scalata.height()) // 2
                painter.drawPixmap(x, y, scalata)
        else:
            painter.fillRect(0, 0, dimensiune, dimensiune, QColor("#E6E6E6"))
            painter.setClipping(False)
            painter.setPen(QColor("#333333"))
            painter.setFont(QFont("Segoe UI Emoji", 28))
            painter.drawText(canvas.rect(), Qt.AlignmentFlag.AlignCenter, "👤")

        if cale_poza and os.path.exists(cale_poza):
            painter.setClipping(False)

        pen = QPen(QColor("black"))
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawEllipse(2, 2, dimensiune - 4, dimensiune - 4)
        painter.end()

        self.lbl_avatar.setPixmap(canvas)

    def alege_poza(self):
        cale_fisier, _ = QFileDialog.getOpenFileName(
            self,
            "Choose profile photo",
            BASE_DIR,
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if not cale_fisier:
            return

        os.makedirs(AVATARS_DIR, exist_ok=True)
        ext = os.path.splitext(cale_fisier)[1].lower() or ".png"
        nume_unic = f"user_{self.user_id if self.user_id else 'default'}{ext}"
        destinatie = os.path.join(AVATARS_DIR, nume_unic)

        sursa = QPixmap(cale_fisier)
        if sursa.isNull():
            QMessageBox.warning(self, "Error", "Could not load selected image!")
            return

        sursa.save(destinatie)
        self.selected_avatar_path = destinatie
        self.afiseaza_avatar(self.selected_avatar_path)

    def salveaza_profil(self):
        if not self.user_id:
            QMessageBox.warning(self, "Error", "No active user profile found to update!")
            return

        descriere = self.bio_text.toPlainText().strip()
        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET avatar_path = ?, bio = ? WHERE id = ?",
            (self.selected_avatar_path, descriere, self.user_id)
        )
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Saved", "Your profile photo and description have been saved!")

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class paginadestart(QMainWindow):
    def __init__(self, fereastra_alege=None, current_user_email=None):
        super().__init__()
        self.fereastra_alege = fereastra_alege
        self.current_user_email = current_user_email
        self.setWindowTitle('Fitlog - Food/Sport')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        self.selected_date = QDate.currentDate()
        self.week_offset = 0
        self.zile_date = [QDate.currentDate() for _ in range(7)]

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(35, 40, 35, 60)
        layout = QVBoxLayout(widgetprincipal)
        layout.addSpacing(25)

        pixmap_meniu = QPixmap(18, 18)
        pixmap_meniu.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap_meniu)
        pen = QPen(QColor("#444444"))
        pen.setWidth(2)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawLine(3, 4, 15, 4)
        painter.drawLine(3, 9, 15, 9)
        painter.drawLine(3, 14, 15, 14)
        painter.end()

        self.btn_meniu = QPushButton(widgetprincipal)
        self.btn_meniu.setIcon(QIcon(pixmap_meniu))
        self.btn_meniu.setIconSize(QSize(18, 18))
        self.btn_meniu.setGeometry(338, 12, 30, 30)
        self.btn_meniu.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_meniu.setStyleSheet(
            "QPushButton {"
            "    background-color: #F2F2F2;"
            "    border: 1px solid #CCCCCC;"
            "    border-radius: 9px;"
            "}"
            "QPushButton:hover {"
            "    background-color: #E0E0E0;"
            "}"
        )
        self.btn_meniu.clicked.connect(self.deschide_meniu)

        calendar_card = QWidget()
        calendar_card.setObjectName("calendar_card")
        calendar_card.setStyleSheet(
            "#calendar_card {"
            "background-color: #EDEDED;"
            "border-radius: 15px;"
            "}"
        )
        layout_cal = QVBoxLayout(calendar_card)
        layout_cal.setContentsMargins(10, 10, 10, 12)
        layout_cal.setSpacing(8)

        header_cal = QHBoxLayout()
        btn_prev_week = QPushButton("←")
        btn_prev_week.setFixedSize(30, 26)
        btn_prev_week.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_prev_week.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_prev_week.clicked.connect(self.saptamana_anterioara)

        self.lbl_saptamana = QLabel("This week")
        self.lbl_saptamana.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_saptamana.setStyleSheet(
            "color: #555555; font-size: 17px; font-weight: bold; font-family: Segoe UI;"
        )

        btn_next_week = QPushButton("→")
        btn_next_week.setFixedSize(30, 26)
        btn_next_week.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_next_week.setStyleSheet(
            "QPushButton { color: #555555; font-size: 18px; font-weight: bold; background: transparent; border: none; }"
            "QPushButton:hover { color: black; }"
        )
        btn_next_week.clicked.connect(self.saptamana_urmatoare)

        header_cal.addStretch()
        header_cal.addWidget(btn_prev_week)
        header_cal.addSpacing(15)
        header_cal.addWidget(self.lbl_saptamana)
        header_cal.addSpacing(15)
        header_cal.addWidget(btn_next_week)
        header_cal.addStretch()

        layout_cal.addLayout(header_cal)

        grid_zile = QGridLayout()
        grid_zile.setHorizontalSpacing(4)
        grid_zile.setVerticalSpacing(4)

        nume_zile = ["Mon", "Tues", "Wed", "Thr", "Fri", "Sat", "Sun"]
        self.butoane_zile = []

        for i in range(7):
            lbl_zi = QLabel(nume_zile[i])
            lbl_zi.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_zi.setStyleSheet(
                "color: #555555; font-size: 11px; font-weight: bold; font-family: Segoe UI;"
            )
            grid_zile.addWidget(lbl_zi, 0, i, alignment=Qt.AlignmentFlag.AlignCenter)

            btn_zi = QPushButton("01")
            btn_zi.setFixedSize(34, 34)
            btn_zi.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_zi.clicked.connect(self.selecteaza_data)
            grid_zile.addWidget(btn_zi, 1, i, alignment=Qt.AlignmentFlag.AlignCenter)
            self.butoane_zile.append(btn_zi)

        layout_cal.addLayout(grid_zile)
        self.actualizeaza_calendar()

        layout.addWidget(calendar_card)
        layout.addSpacing(20)

        textwelcome = QLabel("Welcome to your fitness journal!")
        textwelcome.setStyleSheet("color: white; font-size: 35px; font-weight: bold; font-family: Segoe UI;")
        textwelcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        textwelcome.setWordWrap(True)
        layout.addWidget(textwelcome)
        layout.addSpacing(25)
        textinterest = QLabel("Choose your interest")
        textinterest.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(textinterest, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(20)
        Sport = QPushButton("Sport")
        Sport.setFixedHeight(50)
        Sport.setFixedWidth(200)
        Sport.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Sport.setGraphicsEffect(shadow)
        layout.addWidget(Sport, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(15)

        Food = QPushButton("Food")
        Food.setFixedHeight(50)
        Food.setFixedWidth(200)
        Food.setStyleSheet(Sport.styleSheet())
        shadow2 = QGraphicsDropShadowEffect()
        shadow2.setBlurRadius(0)
        shadow2.setOffset(0, 5)
        shadow2.setColor(QColor(85, 85, 85))
        Food.setGraphicsEffect(shadow2)
        layout.addWidget(Food, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addStretch()
        Sport.clicked.connect(self.meniusport)
        Food.clicked.connect(self.meniumancare)

        self.overlay = QPushButton(widgetprincipal)
        self.overlay.setGeometry(0, 0, 380, 720)
        self.overlay.setStyleSheet("background-color: rgba(0, 0, 0, 110); border: none;")
        self.overlay.clicked.connect(self.inchide_meniu)
        self.overlay.hide()

        self.sidebar = QWidget(widgetprincipal)
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setGeometry(140, 0, 240, 720)
        self.sidebar.setStyleSheet(
            "#sidebar {"
            "    background-color: #F5F5F5;"
            "    border-top-left-radius: 22px;"
            "    border-bottom-left-radius: 22px;"
            "    border-left: 1px solid #CCCCCC;"
            "}"
        )
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(20, 20, 20, 40)
        sidebar_layout.setSpacing(15)

        sidebar_header = QHBoxLayout()
        lbl_meniu = QLabel("Menu")
        lbl_meniu.setStyleSheet("color: #222222; font-size: 24px; font-weight: bold; font-family: Segoe UI;")
        sidebar_header.addWidget(lbl_meniu)
        sidebar_header.addStretch()

        btn_inchide = QPushButton("✕")
        btn_inchide.setFixedSize(36, 36)
        btn_inchide.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_inchide.setStyleSheet(
            "QPushButton {"
            "    color: #444444;"
            "    font-size: 18px;"
            "    font-weight: bold;"
            "    background-color: #E6E6E6;"
            "    border: none;"
            "    border-radius: 10px;"
            "}"
            "QPushButton:hover {"
            "    background-color: #D4D4D4;"
            "    color: black;"
            "}"
        )
        btn_inchide.clicked.connect(self.inchide_meniu)
        sidebar_header.addWidget(btn_inchide)

        sidebar_layout.addLayout(sidebar_header)
        sidebar_layout.addSpacing(15)

        stil_optiune_meniu = (
            "QPushButton {"
            "    background-color: white;"
            "    color: #222222;"
            "    border: 1px solid #DCDCDC;"
            "    border-radius: 14px;"
            "    padding: 12px 16px;"
            "    font-size: 17px;"
            "    font-weight: bold;"
            "    font-family: Segoe UI;"
            "    text-align: left;"
            "}"
            "QPushButton:hover {"
            "    background-color: pink;"
            "    color: white;"
            "    border: 1px solid black;"
            "}"
        )

        btn_opt_calendar = QPushButton("Calendar")
        btn_opt_calendar.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_calendar.setStyleSheet(stil_optiune_meniu)
        btn_opt_calendar.clicked.connect(self.deschide_calendar)
        sidebar_layout.addWidget(btn_opt_calendar)

        btn_opt_progres = QPushButton("Progress")
        btn_opt_progres.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_progres.setStyleSheet(stil_optiune_meniu)
        btn_opt_progres.clicked.connect(self.deschide_progres)
        sidebar_layout.addWidget(btn_opt_progres)

        btn_opt_politica = QPushButton("Help")
        btn_opt_politica.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_politica.setStyleSheet(stil_optiune_meniu)
        btn_opt_politica.clicked.connect(self.deschide_politica)
        sidebar_layout.addWidget(btn_opt_politica)

        btn_opt_cont = QPushButton("Account")
        btn_opt_cont.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_cont.setStyleSheet(stil_optiune_meniu)
        btn_opt_cont.clicked.connect(self.deschide_cont)
        sidebar_layout.addWidget(btn_opt_cont)

        sidebar_layout.addStretch()
        self.sidebar.hide()

        self.btn_meniu.raise_()
        self.setCentralWidget(widgetprincipal)

    def deschide_meniu(self):
        self.overlay.show()
        self.overlay.raise_()
        self.sidebar.show()
        self.sidebar.raise_()

    def inchide_meniu(self):
        self.sidebar.hide()
        self.overlay.hide()

    def deschide_calendar(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaCalendar(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_progres(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaProgres(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_politica(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaPoliticaAjutor(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def deschide_cont(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaCont(fereastra_inapoi=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def actualizeaza_calendar(self):
        azi = QDate.currentDate()
        luni_curenta = azi.addDays(-(azi.dayOfWeek() - 1))
        luni_afisata = luni_curenta.addDays(self.week_offset * 7)
        duminica_afisata = luni_afisata.addDays(6)

        if self.week_offset == 0:
            self.lbl_saptamana.setText("This week")
        else:
            self.lbl_saptamana.setText(f"{luni_afisata.toString('dd MMM')} - {duminica_afisata.toString('dd MMM')}")

        for i in range(7):
            data_zi = luni_afisata.addDays(i)
            self.zile_date[i] = data_zi
            btn = self.butoane_zile[i]
            btn.setText(data_zi.toString("dd"))

            if data_zi == self.selected_date:
                btn.setStyleSheet(
                    "QPushButton {"
                    "background-color: #F26B6B;"
                    "color: white;"
                    "border: none;"
                    "border-radius: 8px;"
                    "font-size: 16px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                    "}"
                )
            elif data_zi == azi:
                btn.setStyleSheet(
                    "QPushButton {"
                    "background-color: transparent;"
                    "color: #F26B6B;"
                    "border: 1px solid #F26B6B;"
                    "border-radius: 8px;"
                    "font-size: 16px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                    "}"
                )
            else:
                btn.setStyleSheet(
                    "QPushButton {"
                    "background-color: transparent;"
                    "color: #777777;"
                    "border: none;"
                    "border-radius: 8px;"
                    "font-size: 16px;"
                    "font-weight: bold;"
                    "font-family: Segoe UI;"
                    "}"
                    "QPushButton:hover {"
                    "background-color: #DFDFDF;"
                    "}"
                )

    def saptamana_anterioara(self):
        self.week_offset -= 1
        self.actualizeaza_calendar()

    def saptamana_urmatoare(self):
        self.week_offset += 1
        self.actualizeaza_calendar()

    def selecteaza_data(self):
        buton_apasat = self.sender()
        if buton_apasat in self.butoane_zile:
            idx = self.butoane_zile.index(buton_apasat)
            self.selected_date = self.zile_date[idx]
            self.actualizeaza_calendar()

    def meniusport(self):
        self.fereastranoua = sport(fereastra_sport=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()

    def meniumancare(self):
        self.fereastranoua = food(fereastra_food=self, current_user_email=self.current_user_email)
        self.fereastranoua.show()
        self.hide()


class inregistrare2(QMainWindow):
    def __init__(self, user_data=None, fereastra_sign2=None):
        super().__init__()
        self.user_data = user_data or {}
        self.fereastra_sign2 = fereastra_sign2
        self.setWindowTitle('Fitlog - Sign in')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()
        textsignin = QLabel("Sign in")
        textsignin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textsignin)

        layout.addLayout(header_layout)

        layout.addSpacing(60)
        textpagina = QLabel("2/2")
        textpagina.setStyleSheet("color: white; font-size: 15px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(textpagina, 0, alignment=Qt.AlignmentFlag.AlignRight)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        Height = QLabel("Height:")
        Height.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.Heighttext = QLineEdit()
        self.Heighttext.setValidator(QIntValidator(1, 300, self))
        self.Heighttext.setPlaceholderText("Write...")
        self.Heighttext.setFixedHeight(40)
        self.Heighttext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        Weight = QLabel("Weight:")
        Weight.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.Weighttext = QLineEdit("")
        self.Weighttext.setValidator(QIntValidator(1, 300, self))
        self.Weighttext.setFixedHeight(40)
        self.Weighttext.setPlaceholderText("Write....")
        self.Weighttext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        Goal = QLabel("Goal:")
        Goal.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.sagetica1 = QComboBox()
        self.sagetica1.addItem("Get toned")
        self.sagetica1.addItem("Gain muscle and weight")
        self.sagetica1.addItem("Gain muscle and lose weight")
        self.sagetica1.setPlaceholderText("Choose")
        self.sagetica1.setFixedHeight(40)
        self.sagetica1.setStyleSheet(
            "QComboBox {"
            "    background-color: white;"
            "    color: black;"
            "    border: 1px solid black;"
            "    border-radius: 20px;"
            "    padding: 10px 15px;"
            "    font-size: 15px;"
            "    font-weight: bold;"
            "    font-family:Segoe UI;"
            "}"
            "QComboBox:hover {"
            "    border: 1px solid pink;"
            "}"
            "QComboBox::drop-down {"
            "    subcontrol-origin: padding;"
            "    subcontrol-position: top right;"
            "    width: 35px;"
            "    border-left: 1px solid white;"
            "}"
            "QComboBox QAbstractItemView {"
            "    background-color: pink;"
            "    color: black;"
            "    font-family: Segoe UI;"
            "    border: 1px solid white;"
            "    selection-background-color: pink;"
            "    selection-color: white;"
            "    outline: none;"
            "}"
        )
        question = QLabel("Are you an athlete?")
        question.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )

        self.sagetica2 = QComboBox()
        self.sagetica2.addItem("Yes")
        self.sagetica2.addItem("No")
        self.sagetica2.setPlaceholderText("Choose")
        self.sagetica2.setFixedHeight(40)
        self.sagetica2.setStyleSheet(
            "QComboBox {"
            "    background-color: white;"
            "    color: black;"
            "    border: 1px solid black;"
            "    border-radius: 20px;"
            "    padding: 10px 15px;"
            "    font-size: 15px;"
            "    font-weight: bold;"
            "    font-family:Segoe UI;"
            "}"
            "QComboBox:hover {"
            "    border: 1px solid pink;"
            "}"
            "QComboBox::drop-down {"
            "    subcontrol-origin: padding;"
            "    subcontrol-position: top right;"
            "    width: 35px;"
            "    border-left: 1px solid white;"
            "}"
            "QComboBox QAbstractItemView {"
            "    background-color: pink;"
            "    color: black;"
            "    font-family: Segoe UI;"
            "    border: 1px solid white;"
            "    selection-background-color: pink;"
            "    selection-color: white;"
            "    outline: none;"
            "}"
        )

        Createaccount = QPushButton("Create account")
        Createaccount.setFixedHeight(30)
        Createaccount.setFixedWidth(160)
        Createaccount.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 15px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Createaccount.setGraphicsEffect(shadow)

        layout.addWidget(card)
        layoutcard.addSpacing(5)
        layoutcard.addWidget(Height)
        layoutcard.addWidget(self.Heighttext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Weight)
        layoutcard.addWidget(self.Weighttext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Goal)
        layoutcard.addWidget(self.sagetica1)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(question)
        layoutcard.addWidget(self.sagetica2)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Createaccount, alignment=Qt.AlignmentFlag.AlignHCenter)
        layoutcard.addSpacing(10)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
                            QScrollArea {
                                border: none;
                                background: transparent;
                            }
                            QScrollBar:vertical {
                                border: none;
                                background: rgba(0, 0, 0, 0.05);
                                width: 4px;                      
                                margin: 0px;
                                border-radius: 2px;
                            }

                            QScrollBar::handle:vertical {
                                background: rgba(0, 0, 0, 0.35);
                                min-height: 30px;
                                border-radius: 2px;
                            }

                            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                                height: 0px;
                            }
                        """)
        layout.addWidget(scroll)
        layout.addStretch()
        Createaccount.clicked.connect(self.paginadestart)
        self.setCentralWidget(widgetprincipal)

    def paginadestart(self):
        if self.Heighttext.text().strip() == "" or self.Weighttext.text().strip() == "" or self.sagetica1.currentIndex() == -1 or self.sagetica2.currentIndex() == -1:
            QMessageBox.warning(self, "Error", "Please fill in all fields!")
            return

        email_utilizator = self.user_data.get('email')

        try:
            conn = sqlite3.connect("fitlog.db")
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (fullname, age, email, password, height, weight, goal, is_athlete, avatar_path, bio)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, '', '')
            ''', (
                self.user_data.get('fullname'),
                int(self.user_data.get('age', 0)),
                email_utilizator,
                hash_password(self.user_data.get('password', '')),
                int(self.Heighttext.text()),
                int(self.Weighttext.text()),
                self.sagetica1.currentText(),
                self.sagetica2.currentText()
            ))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Success", "Account created successfully!")
            self.fereastranoua = paginadestart(fereastra_alege=self, current_user_email=email_utilizator)
            self.fereastranoua.show()
            self.hide()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "An account with this email already exists!")

    def go_back(self):
        if self.fereastra_sign2:
            self.fereastra_sign2.show()
            self.close()


class inregistrare(QMainWindow):
    def __init__(self, fereastra_sign=None):
        super().__init__()
        self.fereastra_sign = fereastra_sign
        self.setWindowTitle('Fitlog - Sign in')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 4, 40, 70)
        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        textsignin = QLabel("Sign in")
        textsignin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textsignin)

        layout.addLayout(header_layout)
        layout.addSpacing(80)
        textpagina = QLabel("1/2")
        textpagina.setStyleSheet("color: white; font-size: 15px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(textpagina, 0, alignment=Qt.AlignmentFlag.AlignRight)
        layout.addSpacing(0)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        fullname = QLabel("Full Name:")
        fullname.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.fullnametext = QLineEdit()
        self.fullnametext.setPlaceholderText("Write...")
        self.fullnametext.setFixedHeight(40)
        self.fullnametext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        age = QLabel("Age:")
        age.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.agetext = QLineEdit("")
        self.agetext.setValidator(QIntValidator(1, 120, self))
        self.agetext.setFixedHeight(40)
        self.agetext.setPlaceholderText("Write....")
        self.agetext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        email = QLabel("Email:")
        email.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.emailtext = QLineEdit()
        self.emailtext.setPlaceholderText("Write...")
        self.emailtext.setFixedHeight(40)
        self.emailtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        password = QLabel("Password:")
        password.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )

        self.passwordtext = QLineEdit("")
        self.passwordtext.setFixedHeight(40)
        self.passwordtext.setPlaceholderText("Write....")
        self.passwordtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

        pixmap = QPixmap(24, 24)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji", 12))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👁")
        painter.end()

        self.eye_logare = QAction(QIcon(pixmap), "", self.passwordtext)
        self.eye_logare.setCheckable(True)
        self.eye_logare.triggered.connect(self.arata_parola_logare)
        self.passwordtext.addAction(self.eye_logare, QLineEdit.ActionPosition.TrailingPosition)

        Next = QPushButton("Next")
        Next.setFixedHeight(30)
        Next.setFixedWidth(160)
        Next.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 15px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Next.setGraphicsEffect(shadow)

        layout.addWidget(card)
        layoutcard.addSpacing(5)
        layoutcard.addWidget(fullname)
        layoutcard.addWidget(self.fullnametext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(age)
        layoutcard.addWidget(self.agetext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(email)
        layoutcard.addWidget(self.emailtext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(password)
        layoutcard.addWidget(self.passwordtext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Next, alignment=Qt.AlignmentFlag.AlignHCenter)
        layoutcard.addSpacing(10)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(card)
        scroll.setStyleSheet("""
                    QScrollArea {
                        border: none;
                        background: transparent;
                    }
                    QScrollBar:vertical {
                        border: none;
                        background: rgba(0, 0, 0, 0.05);
                        width: 4px;                      
                        margin: 0px;
                        border-radius: 2px;
                    }

                    QScrollBar::handle:vertical {
                        background: rgba(0, 0, 0, 0.35);
                        min-height: 30px;
                        border-radius: 2px;
                    }

                    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                        height: 0px;
                    }
                """)
        layout.addWidget(scroll)
        layout.addStretch()
        Next.clicked.connect(self.intrareinregistrare2)
        self.setCentralWidget(widgetprincipal)

    def arata_parola_logare(self, checked):
        if checked:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

    def intrareinregistrare2(self):
        fullname = self.fullnametext.text().strip()
        age = self.agetext.text().strip()
        email_curat = self.emailtext.text().strip()
        password = self.passwordtext.text().strip()

        if self.fullnametext.text().strip() == "" or self.agetext.text().strip() == "" or self.emailtext.text().strip() == "" or self.passwordtext.text().strip() == "":
            QMessageBox.warning(self, "Error", "Please fill in all fields!")
            return

        if not is_valid_email(email_curat):
            QMessageBox.warning(self, "Error", "Please enter a valid email address!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ?", (email_curat,))
        user_exist = cursor.fetchone()
        conn.close()

        if user_exist:
            QMessageBox.warning(self, "Error", "An account with this email already exists!")
            return

        user_data = {
            "fullname": fullname,
            "age": age,
            "email": email_curat,
            "password": password
        }
        self.fereastranoua = inregistrare2(user_data=user_data, fereastra_sign2=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_sign:
            self.fereastra_sign.show()
            self.close()


class Parolanoua(QMainWindow):
    def __init__(self, user_email=None, fereastra_parola=None):
        super().__init__()
        self.user_email = user_email
        self.fereastra_parola = fereastra_parola
        self.setWindowTitle('Fitlog - Forgot your password')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        textlogin = QLabel("Code")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(150)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)

        password1 = QLabel("New password:")
        password1.setStyleSheet(
            "color: black; font-size: 23px; font-weight: bold; font-family: Segoe UI;"
        )
        self.passwordtext1 = QLineEdit("")
        self.passwordtext1.setFixedHeight(40)
        self.passwordtext1.setPlaceholderText("Write....")
        self.passwordtext1.setStyleSheet(
            "QLineEdit{color:gray; background-color: white; border: 1px solid black; border-radius: 20px; font-size: 15px; font-family: Segoe UI; font-weight: bold;}"
            "QLineEdit:focus{border : 1px solid pink;}"
        )
        self.passwordtext1.setEchoMode(QLineEdit.EchoMode.Password)

        password2 = QLabel("Confirm new password:")
        password2.setStyleSheet(
            "color: black; font-size: 23px; font-weight: bold; font-family: Segoe UI;"
        )
        self.passwordtext2 = QLineEdit("")
        self.passwordtext2.setFixedHeight(40)
        self.passwordtext2.setPlaceholderText("Write....")
        self.passwordtext2.setStyleSheet(
            "QLineEdit{color:gray; background-color: white; border: 1px solid black; border-radius: 20px; font-size: 15px; font-family: Segoe UI; font-weight: bold;}"
            "QLineEdit:focus{border : 1px solid pink;}"
        )
        self.passwordtext2.setEchoMode(QLineEdit.EchoMode.Password)

        pixmap = QPixmap(24, 24)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji", 12))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👁")
        painter.end()
        icon = QIcon(pixmap)

        self.eye_logare1 = QAction(icon, "", self.passwordtext1)
        self.eye_logare1.setCheckable(True)
        self.eye_logare1.triggered.connect(self.arata_parola_1)
        self.passwordtext1.addAction(self.eye_logare1, QLineEdit.ActionPosition.TrailingPosition)

        self.eye_logare2 = QAction(icon, "", self.passwordtext2)
        self.eye_logare2.setCheckable(True)
        self.eye_logare2.triggered.connect(self.arata_parola_2)
        self.passwordtext2.addAction(self.eye_logare2, QLineEdit.ActionPosition.TrailingPosition)

        Reset = QPushButton("Reset")
        Reset.setFixedHeight(40)
        Reset.setFixedWidth(150)
        Reset.setStyleSheet(
            "QPushButton{color: white; background-color: black; border: none; border-radius: 20px; font-size: 20px; font-family: Segoe UI; font-weight: bold;}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Reset.setGraphicsEffect(shadow)

        layoutcard.addWidget(password1)
        layoutcard.addWidget(self.passwordtext1)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(password2)
        layoutcard.addWidget(self.passwordtext2)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(Reset, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(card)
        layout.addStretch()

        Reset.clicked.connect(self.reseteaza)
        self.setCentralWidget(widgetprincipal)

    def arata_parola_1(self, checked):
        if checked:
            self.passwordtext1.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext1.setEchoMode(QLineEdit.EchoMode.Password)

    def arata_parola_2(self, checked):
        if checked:
            self.passwordtext2.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext2.setEchoMode(QLineEdit.EchoMode.Password)

    def reseteaza(self):
        if self.passwordtext1.text().strip() == "" or self.passwordtext2.text().strip() == "":
            QMessageBox.warning(self, "Error", "Please fill in both password fields!")
            return
        if self.passwordtext1.text() != self.passwordtext2.text():
            QMessageBox.warning(self, "Error", "Passwords do not match!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET password = ? WHERE email = ?", (hash_password(self.passwordtext1.text().strip()), self.user_email))
        conn.commit()
        conn.close()

        QMessageBox.information(self, "Success", "Password reset successfully!")
        self.fereastra_logare = logare(fereastra_anterioara=self)
        self.fereastra_logare.show()
        self.hide()

    def go_back(self):
        if self.fereastra_parola:
            self.fereastra_parola.show()
            self.close()


class Code(QMainWindow):
    def __init__(self, user_email=None, fereastra_send=None):
        super().__init__()
        self.user_email = user_email
        self.fereastra_send = fereastra_send
        self.setWindowTitle('Fitlog - Forgot your password')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        self.timp_ramas = 120
        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.actualizeaza_cronometru)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)

        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        textlogin = QLabel("Code")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(120)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        cod = QLabel("Enter your code:")
        cod.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )

        layoutcard.addWidget(cod)
        layoutcard.addSpacing(10)
        layout_code_boxes = QHBoxLayout()
        stil_liniuta = "QLineEdit { border: none; border-bottom: 3px solid black; font-size: 22px; font-weight: bold; background: transparent; } QLineEdit:focus { border-bottom: 3px solid pink; }"

        self.inputs = []
        for i in range(4):
            box = QLineEdit()
            box.setValidator(QIntValidator(0, 9, self))
            box.setFixedWidth(35)
            box.setFixedHeight(45)
            box.setMaxLength(1)
            box.setAlignment(Qt.AlignmentFlag.AlignCenter)
            box.setStyleSheet(stil_liniuta)
            box.installEventFilter(self)
            layout_code_boxes.addWidget(box)
            self.inputs.append(box)

        self.inputs[0].textChanged.connect(lambda t: self.inputs[1].setFocus() if t else None)
        self.inputs[1].textChanged.connect(lambda t: self.inputs[2].setFocus() if t else None)
        self.inputs[2].textChanged.connect(lambda t: self.inputs[3].setFocus() if t else None)

        layoutcard.addLayout(layout_code_boxes)
        layoutcard.addSpacing(15)
        self.label_timer = QLabel("02:00")
        self.label_timer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_timer.setStyleSheet(
            "color: #D32F2F;"
            "font-size: 20px;"
            "font-weight: bold;"
            "font-family: Segoe UI;"
        )
        layoutcard.addWidget(self.label_timer)
        intrebare = QPushButton("Resend code")
        intrebare.setCursor(Qt.CursorShape.PointingHandCursor)
        intrebare.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 16px; "
            "    font-family: 'Segoe UI'; "
            "    background: transparent; "
            "    border: none; "
            "    text-align: left; "
            "}"
            "QPushButton:hover {"
            "    color: blue; "
            "    text-decoration: underline; "
            "}"
        )
        intrebare.clicked.connect(self.resend_code)

        self.Verify = QPushButton("Verify")
        self.Verify.setFixedHeight(40)
        self.Verify.setFixedWidth(160)
        self.Verify.setStyleSheet(
            "QPushButton{color: white; background-color: black; border-radius: 15px; font-size: 15px; font-weight: bold; font-family: Segoe UI;}")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        self.Verify.setGraphicsEffect(shadow)
        layoutcard.addWidget(intrebare, alignment=Qt.AlignmentFlag.AlignRight)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(self.Verify, alignment=Qt.AlignmentFlag.AlignHCenter)
        layoutcard.addSpacing(10)
        layout.addWidget(card)
        layout.addStretch()
        self.Verify.clicked.connect(self.facemparolanoua)
        self.setCentralWidget(widgetprincipal)
        self.timer.start()

    def actualizeaza_cronometru(self):
        if self.timp_ramas > 0:
            self.timp_ramas -= 1
            minute = self.timp_ramas // 60
            secunde = self.timp_ramas % 60
            self.label_timer.setText(f"{minute:02d}:{secunde:02d}")
        else:
            self.timer.stop()
            self.label_timer.setText("Code expired!")
            self.Verify.setEnabled(False)

    def resend_code(self):
        self.timp_ramas = 120
        self.label_timer.setText("02:00")
        self.Verify.setEnabled(True)
        self.timer.start()

        for input_box in self.inputs:
            input_box.clear()
        self.inputs[0].setFocus()

    def eventFilter(self, source, event):
        if event.type() == QEvent.Type.KeyPress and event.key() == Qt.Key.Key_Backspace:
            if source in self.inputs:
                idx = self.inputs.index(source)
                if source.text() == "" and idx > 0:
                    self.inputs[idx - 1].setFocus()
                    self.inputs[idx - 1].clear()
                    return True
        return super().eventFilter(source, event)

    def facemparolanoua(self):
        if any(box.text().strip() == "" for box in self.inputs):
            QMessageBox.warning(self, "Error", "Please enter the full code!")
            return
        self.fereastranoua = Parolanoua(user_email=self.user_email, fereastra_parola=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_send:
            self.fereastra_send.show()
            self.close()


class Uitareparola(QMainWindow):
    def __init__(self, fereastra_uitare=None):
        super().__init__()
        self.fereastra_uitare = fereastra_uitare
        self.setWindowTitle('Fitlog - Forgot your password')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)
        header_layout.addStretch()

        textlogin = QLabel("Code")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(140)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        email = QLabel("Write your email to \nreceive a code:")
        email.setStyleSheet(
            "color: black;"
            " font-size: 20px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.emailtext = QLineEdit()
        self.emailtext.setPlaceholderText("Write...")
        self.emailtext.setFixedHeight(40)
        self.emailtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )
        sendcode = QPushButton("Send Code")
        sendcode.setFixedHeight(40)
        sendcode.setFixedWidth(150)
        sendcode.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        sendcode.setGraphicsEffect(shadow)
        layoutcard.addWidget(email)
        layoutcard.addWidget(self.emailtext)
        layoutcard.addSpacing(20)
        layoutcard.addWidget(sendcode, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(card)
        layout.addStretch()
        sendcode.clicked.connect(self.primirecod)
        self.setCentralWidget(widgetprincipal)

    def primirecod(self):
        email_curat = self.emailtext.text().strip()
        if email_curat == "":
            QMessageBox.warning(self, "Error", "Please enter your email address!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ?", (email_curat,))
        user_exist = cursor.fetchone()
        conn.close()

        if not user_exist:
            QMessageBox.warning(self, "Error", "No account found with this email!")
            return

        self.fereastranoua = Code(user_email=email_curat, fereastra_send=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_uitare:
            self.fereastra_uitare.show()
            self.close()


class logare(QMainWindow):
    def __init__(self, fereastra_anterioara=None):
        super().__init__()
        self.fereastra_anterioara = fereastra_anterioara
        self.setWindowTitle('Fitlog - Log In')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)
        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 5, 40, 70)

        layout = QVBoxLayout(widgetprincipal)
        header_layout = QHBoxLayout()

        btn_back = QPushButton("←")
        btn_back.setFixedSize(40, 40)
        btn_back.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_back.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 26px; "
            "    font-weight: bold; "
            "    background: transparent; "
            "    border: none; "
            "}"
            "QPushButton:hover {"
            "    color: white; "
            "}"
        )
        btn_back.clicked.connect(self.go_back)
        header_layout.addWidget(btn_back)

        header_layout.addStretch()

        textlogin = QLabel("Log in")
        textlogin.setStyleSheet("color: white; font-size: 25px; font-weight: bold; font-family: Segoe UI;")
        header_layout.addWidget(textlogin)

        layout.addLayout(header_layout)
        layout.addSpacing(140)
        card = QWidget()
        card.setObjectName('card')
        card.setStyleSheet(
            "#card{"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 10px;"
            "}"
        )
        layoutcard = QVBoxLayout(card)
        email = QLabel("Email:")
        email.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.emailtext = QLineEdit()
        self.emailtext.setPlaceholderText("Write...")
        self.emailtext.setFixedHeight(40)
        self.emailtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit::focus{"
            "border : 1px solid pink;"
            "}"
        )

        password = QLabel("Password:")
        password.setStyleSheet(
            "color: black;"
            " font-size: 25px; "
            "font-weight: bold; "
            "font-family: Segoe UI;"
        )
        self.passwordtext = QLineEdit("")
        self.passwordtext.setFixedHeight(40)
        self.passwordtext.setPlaceholderText("Write....")
        self.passwordtext.setStyleSheet(
            "QLineEdit{"
            "color:gray;"
            "background-color: white;"
            "border: 1px solid black;"
            "border-radius: 20px;"
            "font-size: 15px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QLineEdit:focus{"
            "border : 1px solid pink;"
            "}"
        )
        self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

        pixmap = QPixmap(24, 24)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji", 12))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👁")
        painter.end()

        self.eye_logare = QAction(QIcon(pixmap), "", self.passwordtext)
        self.eye_logare.setCheckable(True)
        self.eye_logare.triggered.connect(self.arata_parola_logare)
        self.passwordtext.addAction(self.eye_logare, QLineEdit.ActionPosition.TrailingPosition)

        intrebare = QPushButton("Forgot your password?")
        intrebare.setCursor(Qt.CursorShape.PointingHandCursor)
        intrebare.setStyleSheet(
            "QPushButton {"
            "    color: black; "
            "    font-size: 12px; "
            "    font-family: 'Segoe UI'; "
            "    background: transparent; "
            "    border: none; "
            "    text-align: left; "
            "}"
            "QPushButton:hover {"
            "    color: blue; "
            "    text-decoration: underline; "
            "}"
        )
        intrebare.clicked.connect(self.uitareparola)
        Getin = QPushButton("Get in")
        Getin.setFixedHeight(40)
        Getin.setFixedWidth(150)
        Getin.setStyleSheet(
            "QPushButton{"
            "color: white;"
            "background-color: black;"
            "border: none;"
            "border-radius: 20px;"
            "font-size: 20px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        Getin.setGraphicsEffect(shadow)

        layoutcard.addWidget(email)
        layoutcard.addWidget(self.emailtext)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(password)
        layoutcard.addWidget(self.passwordtext)
        layoutcard.addWidget(intrebare)
        layoutcard.addSpacing(15)
        layoutcard.addWidget(Getin, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(card)
        layout.addStretch()
        Getin.clicked.connect(self.intrarecont)
        self.setCentralWidget(widgetprincipal)

    def arata_parola_logare(self, checked):
        if checked:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.passwordtext.setEchoMode(QLineEdit.EchoMode.Password)

    def intrarecont(self):
        email_curat = self.emailtext.text().strip()
        parola_introdusa = self.passwordtext.text().strip()

        if email_curat == "" or parola_introdusa == "":
            QMessageBox.warning(self, "Error", "Please enter your email and password!")
            return

        conn = sqlite3.connect("fitlog.db")
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ? AND password = ?", (email_curat, hash_password(parola_introdusa)))
        user = cursor.fetchone()
        conn.close()

        if user:
            self.fereastra_start = paginadestart(fereastra_alege=self, current_user_email=email_curat)
            self.fereastra_start.show()
            self.hide()
        else:
            QMessageBox.warning(self, "Error", "Invalid email or password!")

    def uitareparola(self):
        self.fereastra_uitare_parola = Uitareparola(fereastra_uitare=self)
        self.fereastra_uitare_parola.show()
        self.hide()

    def go_back(self):
        if self.fereastra_anterioara:
            self.fereastra_anterioara.show()
            self.close()


class primaclasa(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Fitlog')
        self.resize(380, 720)
        self.setFixedHeight(720)
        self.setFixedWidth(380)

        widgetprincipal = QWidget()
        widgetprincipal.setObjectName('widgetprincipal')
        widgetprincipal.setStyleSheet(
            f"#widgetprincipal{{\n"
            f"border-image:url({BG_PATH});\n"
            f"}}"
        )
        widgetprincipal.setContentsMargins(40, 70, 40, 70)

        layout = QVBoxLayout(widgetprincipal)

        titlu = QLabel("Hello!")
        titlu.setStyleSheet("color: white; font-size: 50px; font-weight: bold; font-family: Segoe UI;")
        layout.addWidget(titlu, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addSpacing(30)

        signin = QPushButton("Sign in")
        signin.setFixedHeight(50)
        signin.setFixedWidth(200)
        signin.setStyleSheet(
            "QPushButton{"
            "background-color: white;"
            "border: none;"
            "border-radius: 25px;"
            "font-size: 25px;"
            "font-family: Segoe UI;"
            "font-weight: bold;"
            "}"
            "QPushButton:hover{"
            "color: white;"
            "background-color: black;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(0)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(85, 85, 85))
        signin.setGraphicsEffect(shadow)
        layout.addWidget(signin, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(15)

        login = QPushButton("Log in")
        login.setFixedHeight(50)
        login.setFixedWidth(200)
        login.setStyleSheet(signin.styleSheet())
        shadow2 = QGraphicsDropShadowEffect()
        shadow2.setBlurRadius(0)
        shadow2.setOffset(0, 5)
        shadow2.setColor(QColor(85, 85, 85))
        login.setGraphicsEffect(shadow2)
        layout.addWidget(login, alignment=Qt.AlignmentFlag.AlignHCenter)

        layout.addSpacing(30)

        urare = QLabel("Be prepared to change your life!")
        urare.setStyleSheet("color: white; font-size: 35px; font-weight: bold; font-family: Segoe UI;")

        urare.setAlignment(Qt.AlignmentFlag.AlignCenter)
        urare.setWordWrap(True)

        layout.addWidget(urare)

        layout.addStretch()
        login.clicked.connect(self.intrarelogare)
        signin.clicked.connect(self.intrareinregistrare)
        self.setCentralWidget(widgetprincipal)

    def intrarelogare(self):
        self.fereastra_logare = logare(fereastra_anterioara=self)
        self.fereastra_logare.show()
        self.hide()

    def intrareinregistrare(self):
        self.fereastra_inregistrare = inregistrare(fereastra_sign=self)
        self.fereastra_inregistrare.show()
        self.hide()


if __name__ == "__main__":
    init_db()
    app = QApplication(sys.argv)
    app_principal = primaclasa()

    def arata_aplicatia():
        app_principal.show()

    splash = SplashScreen(on_finished=arata_aplicatia)
    splash.show()

    sys.exit(app.exec())