#Homework
import PIL
from PIL import Image; from PIL import ImageQt
from PIL import ImageEnhance; from PyQt6.QtGui import QPixmap
import os; import sys; import random; import string; import math
import datetime; import json; import re; import csv; import PyQt6.QtCore 
from PyQt6 import QtWidgets; import numpy as np

app = QtWidgets.QApplication(sys.argv)

main_label = QtWidgets.QLabel("Картинка которую вы выберите будет показана здесь")
main_label.setFixedSize(400, 400)
main_label.setStyleSheet("border: 1px solid black;")
main_label.setAlignment(PyQt6.QtCore.Qt.AlignmentFlag.AlignCenter)
main_label.show()

select_folder_button = QtWidgets.QPushButton("Выбрать папку с изображениями")
select_folder_button.setFixedSize(200, 40)
select_folder_button.show()

images_list = QtWidgets.QListWidget()
images_list.setFixedSize(200, 400)
images_list.show()

rotate_button = QtWidgets.QPushButton("Повернуть изображение на 90°")
rotate_button.setFixedSize(200, 40)
rotate_button.show()

black_white_button = QtWidgets.QPushButton("Преобразовать в черно-белое")
black_white_button.setFixedSize(200, 40)
black_white_button.show()

sharpen_button = QtWidgets.QPushButton("Повысить резкость")
sharpen_button.setFixedSize(200, 40)
sharpen_button.show()

desharpen_button = QtWidgets.QPushButton("Понизить резкость")
desharpen_button.setFixedSize(200, 40)
desharpen_button.show()

reset_button = QtWidgets.QPushButton("Сбросить изменения")
reset_button.setFixedSize(200, 40)
reset_button.show()

window = QtWidgets.QWidget()
layout = QtWidgets.QHBoxLayout()
layout.addWidget(images_list)
layout.addWidget(main_label)
QVGrid = QtWidgets.QGridLayout()
QVGrid.addWidget(reset_button, 5, 0)
QVGrid.addWidget(select_folder_button, 0, 0)
QVGrid.addWidget(rotate_button, 1, 0)
QVGrid.addWidget(black_white_button, 2, 0)
QVGrid.addWidget(sharpen_button, 3, 0)
QVGrid.addWidget(desharpen_button, 4, 0)
layout.addLayout(QVGrid)
window.setLayout(layout)
window.setWindowTitle("Просмотрщик изображений")
window.show()

class image_processor():
    def __init__(self):
        self.dir = None
        self.image = None
        self.filename = None
        self.savedir = "Modified/"
        
    def load_images_from_folder(folder):
    images = []
    for filename in os.listdir(folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            images.append(os.path.join(folder, filename))
    return images

    def on_select_folder():
        folder = QtWidgets.QFileDialog.getExistingDirectory(None, "Выберите папку с изображениями", "")
        if folder:
            images = load_images_from_folder(folder)
            images_list.clear()
            for image_path in images:
                images_list.addItem(image_path)
    select_folder_button.clicked.connect(on_select_folder)

    def on_image_selected():
        selected_items = images_list.selectedItems()
        if selected_items:
            image_path = selected_items[0].text()
            pixmap = PIL.Image.open(image_path)
            pixmap = pixmap.resize((400, 400), PIL.Image.LANCZOS)
            qt_image = PIL.ImageQt.ImageQt(pixmap)
            main_label.setPixmap(PyQt6.QtGui.QPixmap.fromImage(qt_image))
    current_angle = 0

    def rotate_image(angle):
        global current_angle, current_sharpness
        current_angle = (current_angle + angle) % 360
        current_sharpness = current_sharpness
        selected_items = images_list.selectedItems()
        if selected_items:
            image_path = selected_items[0].text()
            pixmap = PIL.Image.open(image_path)
            pixmap = pixmap.rotate(current_angle, expand=True)
            pixmap = pixmap.resize((400, 400), PIL.Image.LANCZOS)
            qt_image = PIL.ImageQt.ImageQt(pixmap)
            main_label.setPixmap(PyQt6.QtGui.QPixmap.fromImage(qt_image))
    rotate_button.clicked.connect(lambda: rotate_image(90))

    def convert_to_black_and_white():
        selected_items = images_list.selectedItems()
        if selected_items:
            image_path = selected_items[0].text()
            pixmap = PIL.Image.open(image_path)
            pixmap = pixmap.convert("L")
            pixmap = pixmap.resize((400, 400), PIL.Image.LANCZOS)
            qt_image = PIL.ImageQt.ImageQt(pixmap)
            main_label.setPixmap(PyQt6.QtGui.QPixmap.fromImage(qt_image))
    black_white_button.clicked.connect(convert_to_black_and_white)

    current_angle = 0
    current_sharpness = 1.0
    def sharpen_image():
        global current_sharpness, current_angle
        current_sharpness = current_sharpness + 0.5
        current_angle = current_angle
        selected_items = images_list.selectedItems()
        images_list.itemSelectionChanged.connect(on_image_selected)

        if selected_items:
            image_path = selected_items[0].text()
            pixmap = PIL.Image.open(image_path)
            enhancer = PIL.ImageEnhance.Sharpness(pixmap)
            pixmap = enhancer.enhance(current_sharpness)
            pixmap = pixmap.resize((400, 400), PIL.Image.LANCZOS)
            qt_image = PIL.ImageQt.ImageQt(pixmap)
            main_label.setPixmap(PyQt6.QtGui.QPixmap.fromImage(qt_image))
    sharpen_button.clicked.connect(sharpen_image)

    def desharpen_image():
        global current_sharpness, current_angle
        current_sharpness = current_sharpness - 0.5
        current_angle = current_angle
        selected_items = images_list.selectedItems()
        images_list.itemSelectionChanged.connect(on_image_selected)
        if selected_items:
            image_path = selected_items[0].text()
            pixmap = PIL.Image.open(image_path)
            enhancer = PIL.ImageEnhance.Sharpness(pixmap)
            pixmap = enhancer.enhance(current_sharpness)
            pixmap = pixmap.resize((400, 400), PIL.Image.LANCZOS)
            qt_image = PIL.ImageQt.ImageQt(pixmap)
            main_label.setPixmap(PyQt6.QtGui.QPixmap.fromImage(qt_image))
    desharpen_button.clicked.connect(desharpen_image)

    def reset_image():
        global current_angle, current_sharpness
        current_angle = 0
        current_sharpness = 1.0
        selected_items = images_list.selectedItems()
        if selected_items:
            image_path = selected_items[0].text()
            pixmap = PIL.Image.open(image_path)
            pixmap = pixmap.resize((400, 400), PIL.Image.LANCZOS)
            qt_image = PIL.ImageQt.ImageQt(pixmap)
            main_label.setPixmap(PyQt6.QtGui.QPixmap.fromImage(qt_image))
    reset_button.clicked.connect(reset_image)
        
images_list.itemSelectionChanged.connect(on_image_selected)
sys.exit(app.exec())