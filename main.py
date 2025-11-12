from PIL import Image, ImageFilter, ImageEnhance
from PyQt5.QtGui import QMovie, QFont, QPixmap
from PyQt5.QtCore import Qt
import json
from os import *
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel, 
                             QVBoxLayout, QRadioButton, QMessageBox, 
                             QHBoxLayout, QGroupBox, QTextEdit, 
                             QListWidget, QLineEdit, QInputDialog, QFileDialog)

formats = ['.png','.jpg','.jpeg','.gif','.bmp']

class ImageEditor():

    def __init__(self,filename,workdir):
        self.filename = filename
        self.original = None
        self.changed = list()
        self.new_name = str('changed'+filename)
        self.workdir = workdir

        for format in formats:
            if filename.endswith(format):
                self.format = format

        self.image_path = path.join(self.workdir, filename)
        self.image = Image.open(self.image_path)
    
    def open(self):
        with Image.open(self.filename) as orig:
            try:
                orig.show()
            except:
                print('Ты мне тут какую-то фигню затираешь')
    
    def reset(self):
        self.image_path = path.join(self.workdir, self.filename)
        self.image = Image.open(self.image_path)

    def rotate(self,rotation):
        self.image = self.image.rotate(rotation,expand=True)
    def grayscale(self):
        self.image = self.image.convert('L')
    def blur(self):
        self.image = self.image.filter(ImageFilter.BLUR)
    def enhance(self):
        enhanced = ImageEnhance.Contrast(self.image)
        self.image = enhanced.enhance(1.5)
    def crop(self,left,up,right,down):
        box = (left, up, right, down)
        self.image = self.image.crop(box)
    def mirror(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)

    def outline(self):
        self.image = self.image.filter(ImageFilter.CONTOUR)
    def emboss(self):
        self.image = self.image.filter(ImageFilter.EMBOSS)
    def smooth(self):
        self.image = self.image.filter(ImageFilter.SMOOTH)
    def sharpness(self):
        self.image = self.image.filter(ImageFilter.SHARPEN)
    def detail(self):
        self.image = self.image.filter(ImageFilter.DETAIL)
    def save(self):
        self.image.save('buffer' + self.format)
    



def fast_label_setup(obj, font_size, is_bold):
    font = QFont('Boulder', font_size)
    font.setBold(is_bold)
    obj.setFont(font)

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Easy Editor')
        self.setFixedSize(900, 525)

        for format in formats:
            if 'buffer'+format in listdir():
                self.cur_buffer_name = 'buffer'+format

        self.extentions = []

        main_layout = QVBoxLayout() 
        content_layout = QHBoxLayout() 
        buttons_layout = QHBoxLayout()  

        folder_button = QPushButton('Папка')
        folder_button.clicked.connect(self.chooseWorkdir)
        
        self.picture = QLabel('Картинка')
        self.picture.setAlignment(Qt.AlignCenter)
        self.picture.setStyleSheet("border: 1px solid gray; background-color: white;")
        self.picture.setMinimumSize(400, 300)
        

        left_button = QPushButton('Лево')
        left_button.clicked.connect(self.left)

        right_button = QPushButton('Право')
        right_button.clicked.connect(self.right)

        mirror_button = QPushButton('Зеркало')
        mirror_button.clicked.connect(self.mirror)

        contrast_button = QPushButton('Резкость')
        contrast_button.clicked.connect(self.enhance)

        gray_button = QPushButton('Ч/Б')
        gray_button.clicked.connect(self.grayscale)

        outline_button = QPushButton('Контур')
        outline_button.clicked.connect(self.outline)

        emboss_button = QPushButton('Emboss')
        emboss_button.clicked.connect(self.emboss)

        smooth_button = QPushButton('Сглаживание')
        smooth_button.clicked.connect(self.smooth)

        sharpness_button = QPushButton('Резкость')
        sharpness_button.clicked.connect(self.sharpness)

        detail_button = QPushButton('detail')
        detail_button.clicked.connect(self.detail)

        save_button = QPushButton('СОХРАНИТЬ')
        save_button.clicked.connect(self.save)

        self.files_list = QListWidget()
        self.files_list.itemClicked.connect(self.displayImage)

   
        buttons_layout.addWidget(left_button)
        buttons_layout.addWidget(right_button)
        buttons_layout.addWidget(mirror_button)
        buttons_layout.addWidget(contrast_button)
        buttons_layout.addWidget(gray_button)
        buttons_layout.addWidget(outline_button)
        buttons_layout.addWidget(emboss_button)
        buttons_layout.addWidget(smooth_button)
        buttons_layout.addWidget(sharpness_button)
        buttons_layout.addWidget(detail_button)
        buttons_layout.addWidget(save_button)
        

        buttons_layout.setSpacing(10)


        left_panel = QVBoxLayout()
        left_panel.addWidget(folder_button)
        left_panel.addWidget(self.files_list)


        center_panel = QVBoxLayout()
        center_panel.addWidget(self.picture)

   
        content_layout.addLayout(left_panel, 1)  
        content_layout.addLayout(center_panel, 5)  

        main_layout.addLayout(content_layout)  
        main_layout.addLayout(buttons_layout) 

        main_layout.setContentsMargins(10, 20, 20, 10)
        main_layout.setSpacing(20)

        self.setLayout(main_layout)
    
    def mirror(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].mirror()
            self.files_dir[file].save()
            self.update_display()
    def crop(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].crop(100,100,100,100)
            self.files_dir[file].save()
            self.update_display()
    def left(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].rotate(90)
            self.files_dir[file].save()
            self.update_display()
    def right(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].rotate(-90)
            self.files_dir[file].save()
            self.update_display()
    def grayscale(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].grayscale()
            self.files_dir[file].save()
            self.update_display()
    def blur(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].blur()
            self.files_dir[file].save()
            self.update_display()
    def enhance(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].enhance()
            self.files_dir[file].save()
            self.update_display()
    def outline(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].outline()
            self.files_dir[file].save()
            self.update_display()
    def emboss(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].emboss()
            self.files_dir[file].save()
            self.update_display()
    def sharpness(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].sharpness()
            self.files_dir[file].save()
            self.update_display()
    def smooth(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].smooth()
            self.files_dir[file].save()
            self.update_display()
    def detail(self):
        if self.files_list.selectedItems():
            file = self.files_list.selectedItems()[0].text()
            self.files_dir[file].detail()
            self.files_dir[file].save()
            self.update_display()
    
    def save(self):
        name = self.files_list.selectedItems()[0].text()
        self.files_dir[name].reset()
        image_path = path.join(self.workdir, 'changed_'+name)
        new_image = Image.open(self.cur_buffer_name)
        new_image.save(image_path, )

    
    def update_display(self):
        for format in formats:
            if 'buffer'+format in listdir():
                self.picture.setPixmap(QPixmap('buffer'+format).scaled(720, 450,
                                           Qt.KeepAspectRatio, Qt.SmoothTransformation))
                self.cur_buffer_name = 'buffer'+format
            else:
                print(listdir(), 'buffer'+format)


    def chooseWorkdir(self):
        self.workdir = QFileDialog.getExistingDirectory()
        try:
            files = listdir(self.workdir)
        except:
            print('they cancelled it :(')
            return 0
        
        self.files_list.clear()
        self.files_dir = {}

        for file in files:
            if not (file.endswith('.png') or file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.gif') or file.endswith('.bmp')):
                files.remove(file)
            else:
                self.files_dir[file] = ImageEditor(file, self.workdir)
                self.files_list.addItem(file)
    
    def displayImage(self):
        name = self.files_list.selectedItems()[0].text()
        self.files_dir[name].reset()
        image_path = path.join(self.workdir, name)
        self.pic = QPixmap(image_path)

        a = Image.open(image_path)
        a.save(self.cur_buffer_name)
        self.pic = self.pic.scaled(720, 450,
                                           Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.picture.setPixmap(self.pic)
        self.chosen_image=self.files_list.selectedItems()[0].text()
if __name__ == '__main__':
    app = QApplication([])
    window = MyWindow()
    window.show()
    app.exec_()