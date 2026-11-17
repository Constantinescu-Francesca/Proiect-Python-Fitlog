import os
import sys
import sqlite3
import hashlib
import re

from PyQt6.QtCore import Qt, QEvent, QTimer, QDate, QSize
from PyQt6.QtGui import QColor, QFont, QIcon, QPainter, QPixmap, QAction, QIntValidator, QPen
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QMainWindow,
    QGraphicsDropShadowEffect, QLineEdit, QComboBox, QHBoxLayout, QScrollArea,
    QMessageBox, QGridLayout
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BG_PATH = os.path.join(BASE_DIR, "pozabackground.jpeg").replace("\\", "/")

def init_db():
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
            is_athlete TEXT
        )
    ''')
    conn.commit()
    conn.close()


def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None


class Upperbody(QMainWindow):
    def __init__(self, fereastra_upper=None):
        super().__init__()
        self.fereastra_upper = fereastra_upper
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
    def __init__(self, fereastra_lower=None):
        super().__init__()
        self.fereastra_lower = fereastra_lower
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
    def __init__(self, fereastra_sport=None):
        super().__init__()
        self.fereastra_sport = fereastra_sport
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
        self.fereastranoua = Upperbody(fereastra_upper=self)
        self.fereastranoua.show()
        self.hide()

    def paginalower(self):
        self.fereastranoua = Lowerbody(fereastra_lower=self)
        self.fereastranoua.show()
        self.hide()

    def go_back(self):
        if self.fereastra_sport:
            self.fereastra_sport.show()
            self.close()


class food(QMainWindow):
    def __init__(self, fereastra_food=None):
        super().__init__()
        self.fereastra_food = fereastra_food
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
    def __init__(self, fereastra_inapoi=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.setWindowTitle('Fitlog - Calendar')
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
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaProgres(QMainWindow):
    def __init__(self, fereastra_inapoi=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.setWindowTitle('Fitlog - Progres')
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
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaPoliticaAjutor(QMainWindow):
    def __init__(self, fereastra_inapoi=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.setWindowTitle('Fitlog - Politica / Ajutor')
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
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class PaginaCont(QMainWindow):
    def __init__(self, fereastra_inapoi=None):
        super().__init__()
        self.fereastra_inapoi = fereastra_inapoi
        self.setWindowTitle('Fitlog - Cont')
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
        layout.addStretch()
        self.setCentralWidget(widgetprincipal)

    def go_back(self):
        if self.fereastra_inapoi:
            self.fereastra_inapoi.show()
            self.close()


class paginadestart(QMainWindow):
    def __init__(self, fereastra_alege=None):
        super().__init__()
        self.fereastra_alege = fereastra_alege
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
        # --- SFÂRȘIT BUTON MENIU ---

        # --- CADRAN CALENDAR SĂPTĂMÂNAL ---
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

        btn_opt_progres = QPushButton("Progres")
        btn_opt_progres.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_progres.setStyleSheet(stil_optiune_meniu)
        btn_opt_progres.clicked.connect(self.deschide_progres)
        sidebar_layout.addWidget(btn_opt_progres)

        btn_opt_politica = QPushButton("Politica / Ajutor")
        btn_opt_politica.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_politica.setStyleSheet(stil_optiune_meniu)
        btn_opt_politica.clicked.connect(self.deschide_politica)
        sidebar_layout.addWidget(btn_opt_politica)

        btn_opt_cont = QPushButton("Cont")
        btn_opt_cont.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_opt_cont.setStyleSheet(stil_optiune_meniu)
        btn_opt_cont.clicked.connect(self.deschide_cont)
        sidebar_layout.addWidget(btn_opt_cont)

        sidebar_layout.addStretch()
        self.sidebar.hide()
        # --- SFÂRȘIT BARĂ LATERALĂ ---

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
        self.fereastranoua = PaginaCalendar(fereastra_inapoi=self)
        self.fereastranoua.show()
        self.hide()

    def deschide_progres(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaProgres(fereastra_inapoi=self)
        self.fereastranoua.show()
        self.hide()

    def deschide_politica(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaPoliticaAjutor(fereastra_inapoi=self)
        self.fereastranoua.show()
        self.hide()

    def deschide_cont(self):
        self.inchide_meniu()
        self.fereastranoua = PaginaCont(fereastra_inapoi=self)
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
        self.fereastranoua = sport(fereastra_sport=self)
        self.fereastranoua.show()
        self.hide()

    def meniumancare(self):
        self.fereastranoua = food(fereastra_food=self)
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

        try:
            conn = sqlite3.connect("fitlog.db")
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (fullname, age, email, password, height, weight, goal, is_athlete)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                self.user_data.get('fullname'),
                int(self.user_data.get('age', 0)),
                self.user_data.get('email'),
                hash_password(self.user_data.get('password', '')),
                int(self.Heighttext.text()),
                int(self.Weighttext.text()),
                self.sagetica1.currentText(),
                self.sagetica2.currentText()
            ))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Success", "Account created successfully!")
            self.fereastranoua = paginadestart(fereastra_alege=self)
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
            "QLineEdit::focus{"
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
            self.fereastra_start = paginadestart(fereastra_alege=self)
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
    app_principal.show()

    sys.exit(app.exec())

