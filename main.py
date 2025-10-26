import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, QVBoxLayout)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class Window1(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hello")
        self.setGeometry(100, 100, 500, 500)
        self.setUpMainWindow()

    def setUpMainWindow(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)


        layout = QVBoxLayout(central_widget)

        hello_label = QLabel("What's app?!")
        hello_label.setAlignment(Qt.AlignCenter)
        hello_label.setStyleSheet("font-size: 20px; font-weight: bold; margin: 10px;")
        layout.addWidget(hello_label)

        image_path = r"pht\317.jpg"
        try:
            if os.path.exists(image_path):
                image_label = QLabel()
                pixmap = QPixmap(image_path)
                scaled_pixmap = pixmap.scaled(490, 380, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                image_label.setPixmap(scaled_pixmap)
                image_label.setAlignment(Qt.AlignCenter)
                layout.addWidget(image_label)
            else:
                print(f"Image not found: {image_path}")
                error_label = QLabel("Изображение не найдено")
                error_label.setAlignment(Qt.AlignCenter)
                layout.addWidget(error_label)
        except Exception as error:
            print(f"Error loading image: {error}")
            error_label = QLabel("Ошибка загрузки изображения")
            error_label.setAlignment(Qt.AlignCenter)
            layout.addWidget(error_label)
        layout.addStretch()


class Window2(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Профиль пользователя")
        self.setGeometry(650, 100, 400, 700)
        self.setUpMainWindow()

    def setUpMainWindow(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        image_path = r"pht\3820.jpg"
        image_label = QLabel()
        try:
            if os.path.exists(image_path):
                pixmap = QPixmap(image_path)
                scaled_pixmap = pixmap.scaled(395, 380, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                image_label.setPixmap(scaled_pixmap)
                image_label.setAlignment(Qt.AlignCenter)
            else:
                print(f"Файл {image_path} не найден")
                image_label.setText("Изображение профиля не найдено")
                image_label.setAlignment(Qt.AlignCenter)
        except Exception as e:
            print(f"Ошибка при загрузке изображения {image_path}: {e}")
            image_label.setText("Ошибка загрузки изображения")
            image_label.setAlignment(Qt.AlignCenter)

        info_layout = QVBoxLayout()
        info_layout.setSpacing(10)

        bio_label = QLabel("Мовсесян Тигран")
        bio_label.setStyleSheet("font-size: 16px; margin: 5px;")
        bio_label.setWordWrap(True)
        info_layout.addWidget(bio_label)

        teach_label = QLabel("Обучаюсь в МАИ на 2 курсе 317 кафедры управление инновациями")
        teach_label.setStyleSheet("font-size: 16px; margin: 5px;")
        teach_label.setWordWrap(True)
        info_layout.addWidget(teach_label)

        skills_label = QLabel("Скиллы: программирование, владение иностранными языками")
        skills_label.setStyleSheet("font-size: 16px; margin: 5px;")
        skills_label.setWordWrap(True)
        info_layout.addWidget(skills_label)

        main_layout.addWidget(image_label)
        main_layout.addLayout(info_layout)
        main_layout.addStretch()


def main():
    app = QApplication(sys.argv)

    main_window = Window1()
    second_window = Window2()
    main_window.show()
    second_window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()