import sys
import res_rc_rc
import threading
import pygame
from functools import partial
from PySide6.QtCore import QSize, Qt, QEvent, Signal, QThread
from PySide6.QtGui import QIcon, QMouseEvent , QIntValidator
from PySide6.QtWidgets import QApplication, QMainWindow, QTextEdit
import copy
import os
import numpy as np
import scipy.fftpack
import sounddevice as sd
import time
from main_window import * 


class last_proj(QMainWindow):
    
    def __init__(self):
        
        super(last_proj, self).__init__()
        
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.window_state = "normal"
        self.previous_state = None
        self.hz_needed =329.63
        self.tuner_thread = None
        
        self.tuner_tick = "1/4"
        self.metronom = None
        self.tuner = None
        self.pushbatton4 = self.ui.pushButton_4

        

        self.dragging = False  # Переменная для отслеживания состояния перетаскивания
        self.drag_position = QPoint(0, 0) # Позиция мыши при нажатии


        self.ui.BPM_line.setPlaceholderText("Введите BPM от 30 до 240")
        self.ui.BPM_line.setValidator(QIntValidator(30, 240, self.ui.BPM_line))

        #Удаляю тутльниый бар
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        central_widget = QWidget()
        

        #дефолт tuner_page    
        #self.ui.stackedWidget.setCurrentWidget(self.ui.tuner_page)
        self.ui.stackedWidget.setCurrentWidget(self.ui.metronom_page)
        #кнопки меню слеева
        self.ui.tuner_button.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.handle_tuner_button()))
        self.ui.metronom_button.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.bt_metronom()))
        self.ui.material_button.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.bt_material()))

        
        self.ui.pushButton_3.clicked.connect(self.starting_metoronom)
        self.ui.closeButton.clicked.connect(self.window().close)
        self.ui.restoreButton.clicked.connect(self.restore_or_maximize_window)
        self.ui.minimizeButton.clicked.connect(self.minimize_application)  # Восстановление/максимизация окна

        self.ui.main_header.mousePressEvent = self.mousePressEvent
        self.ui.main_header.mouseMoveEvent = self.mouseMoveEvent
        self.ui.main_header.mouseReleaseEvent = self.mouseReleaseEvent
    
    def handle_tuner_button(self):
        # Если тюнер уже запущен, не позволяем переключаться на tuner_page
        if self.tuner is not None:
            self.tuner.stop()  # Остановите тюнер
            self.tuner = None  # Обнуляем ссылку на тюнер

    # Переключаемся на tuner_page
        self.ui.stackedWidget.setCurrentWidget(self.ui.tuner_page)
        self.starting_tuner()

    def change_button_color(self, color):
        self.ui.pushButton_4.setStyleSheet(f"background-color: {color};")
    def starting_tuner(self):
        
        
        self.tuner = TunerThread()
        self.t = QThread()
        self.tuner.moveToThread(self.t)
        self.t.started.connect(self.tuner.run)
        #self.tuner.finishsignal.connect(self.t.quit)
       
        self.tuner.updatesignal_tuner.connect(self.update_tuner_text)
        self.tuner.updatesignal_tuner.connect(self.update_progress) 
        self.t.start()
        
    def update_tuner_text(self,text):
        print(text)
        stoka = (f'{list(text[0])[0]}  {list(text[1])[0]}/{list(text[2])[0]}')
        self.ui.label_2.setText(stoka)

    def starting_metoronom(self):
        # Остановите текущий метроном, если он уже запущен
        if  self.metronom is not None:
            self.metronom.stop_metronome()  # Остановка метронома
            self.metronom.wait()  # Ждем завершения потока 
            self.metronom = None  # Обнуляем ссылку на метроном
        else:
            self.ui.comboBox.activated.connect(self.pass_Net_Adap)
            print(self.tuner_tick)
            self.metronom = MetronomThread(int(self.ui.BPM_line.text()),self.tuner_tick,self.pushbatton4)
            self.metronom.change_button_color_signal.connect(self.change_button_color)
            self.metronom.start()  # Запускаем поток метронома
        if self.ui.stackedWidget.currentWidget() != self.ui.tuner_page:
            # Если текущая страница не tuner_page, останавливаем тюнер
            if self.tuner is not None:
                self.tuner.stop()  # Остановите тюнер
                self.tuner.wait()  # Дождитесь завершения потока
                self.tuner = None  # Обнуляем ссылку на тюнер
            

    def closeEvent(self, event):
        # Остановка тюнера и метронома перед закрытием

        if self.metronom is not None:
            self.metronom.stop_metronome()  # Остановка метронома
            self.metronom.wait()  # Ждем завершения потока
            self.metronom = None  # Обнуляем ссылку на метроном


    def pass_Net_Adap(self):
        self.tuner_tick = str(self.ui.comboBox.currentText())       

    
    def bt_metronom(self):
        
       
        self.ui.stackedWidget.setCurrentWidget(self.ui.metronom_page)
    def bt_material(self):
        
            
        self.ui.stackedWidget.setCurrentWidget(self.ui.material_page)
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and self.ui.main_header.rect().contains(event.pos()):  # Используем pos() вместо localPos()
            self.dragging = True
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()  # Используем globalPosition()
            event.accept()  # Принять событие
        
    def mouseMoveEvent(self, event):
         if self.dragging and self.windowState() != Qt.WindowState.WindowMaximized:
            # Используем globalPosition() и преобразуем в QPoint
            self.move(event.globalPosition().toPoint() - self.drag_position)  # Изменено на globalPosition()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.dragging = False

    def changeEvent(self, event):
        if event.type() == event.Type.WindowStateChange:
            # Обновляем состояние окна
            if self.windowState() == Qt.WindowState.WindowMinimized:
                self.previous_state = self.window_state  # Сохраняем предыдущее состояние перед минимизацией
                self.window_state = "minimized"
                print("Состояние окна: минимизировано")
            elif self.windowState() == Qt.WindowState.WindowMaximized:
                self.window_state = "maximized"
                print("Состояние окна: максимизировано")
            elif self.windowState() == Qt.WindowState.WindowNoState:
                self.window_state = "normal"
                print("Состояние окна: нормальное")
        super(last_proj, self).changeEvent(event)

    def restore_or_maximize_window(self):
        if self.windowState() == Qt.WindowState.WindowMinimized:
            # Если окно было минимизировано, восстанавливаем его
            if self.previous_state == "maximized":
                self.showMaximized()  # Максимизация окна
                self.window_state = "maximized"
                print("Состояние окна: максимизировано")
            else:
                self.showNormal()  # Восстановление окна в нормальное состояние
                self.window_state = "normal"
                print("Состояние окна: нормальное")
        elif self.windowState() == Qt.WindowState.WindowMaximized:
            self.showNormal()  # Восстановление окна в нормальное состояние
            self.window_state = "normal"
            print("Состояние окна: нормальное")
        else:
            self.showMaximized()  # Максимизация окна
            self.window_state = "maximized"
            print("Состояние окна: максимизировано")

    def minimize_application(self):
        self.previous_state = self.window_state  # Сохраняем текущее состояние перед минимизацией
        self.showMinimized()
        print("Состояние окна: минимизировано")
    
    def E4(self):
        self.hz_needed = 329.63
    def B3(self):
        self.hz_needed = 246.94
    def G3(self):
        self.hz_needed = 196
    def D3(self):
        self.hz_needed = 146.83
    def A2(self):
        self.hz_needed = 110
    def E2(self):
        self.hz_needed = 82.41
     

    def update_progress(self,text):
            note = list(text[0])[0]
            hz_value = float(list(text[1])[0])
            
            self.ui.E4Button.clicked.connect(self.E4)
            self.ui.B3Button.clicked.connect(self.B3)
            self.ui.G3Button.clicked.connect(self.G3)
            self.ui.D3Button.clicked.connect(self.D3)
            self.ui.A2Button.clicked.connect(self.A2)
            self.ui.E2Button.clicked.connect(self.E2)
            print(self.hz_needed)
            
            progress = int((self.hz_needed-hz_value)/1.8)
            self.ui.circule_label.setText(str(progress))
            if(progress> 20):
                self.ui.progressBar.setValue(-20)
                pprogress =20
            elif(progress<-20):
                self.ui.progressBar.setValue(20)
                progress = -20
            else:
                self.ui.progressBar.setValue(int(progress)*-1)
            '''  
            new_x = 20 * (self.ui.circule_label.x() + (progress*-1))
            new_y = self.ui.circule_label.y()
            self.ui.circule_label.move(new_x, new_y)
            '''
            print(progress)
            #self.ui.progressBar.setValue(hz_needed-hz_value*0.6)
            
            '''
            value = self.ui.progressBar.value() + 1
            progress_width = self.progress_bar.width() * (value / 100)
            self.circle.move(int(progress_width) - self.circle.width() // 2, self.progress_bar.y() - self.circle.height() // 2)
            '''
class TunerThread(QThread):
    finishsignal = Signal()#Cигнал потока для завершения
    updatesignal_tuner = Signal(list)#Сигнал потока обновляюний данные
    def __init__(self):
        super(TunerThread, self).__init__()
        self.is_running = True
    def run(self): #Запуск тюнера
        Win_Size = 48000
        Win_Step = 12000 
        NUM_HPS = 5 
        Sampling_Frequency = 48000 # Частота дискретизации
        Activ_TH = 1e-6 # Порог мощьности звука для активации
        Ralativ_Music_Pitch = 440 # Стандартный музыкальный строй A4
        Backg_Noise = 0.2 # Переменная для расчёта белого шума
        WINDOW_T_LEN = Win_Size / Sampling_Frequency # Длина окна дискретизации в секундах
        SAMPLE_T_LENGTH = 1 / Sampling_Frequency # Длина между двумя записями в секундах
        Delta_Frequency = Sampling_Frequency / Win_Size # Ширена шага повторения преобразование дискретное преобразование Фурье
        Octav_Bands = [50, 100, 200, 400, 800, 1600, 3200, 6400, 12800, 25600]
        Evr_Notes = ["A","A#","B","C","C#","D","D#","E","F","F#","G","G#"] # Символика всех нот
        
        def find_closest_note(pitch):
            i = int(np.round(np.log2(pitch/Ralativ_Music_Pitch)*12))
            closest_note = Evr_Notes[i%12] + str(4 + (i + 9) // 12)
            closest_pitch = Ralativ_Music_Pitch*2**(i/12)
            return closest_note, closest_pitch
        HANN_WINDOW = np.hanning(Win_Size)

        def callback(indata, frames, time, status):
            if not hasattr(callback, "window_samples"):
                callback.window_samples = [0 for _ in range(Win_Size)]
            if not hasattr(callback, "noteBuffer"):
                callback.noteBuffer = ["1","2"]
            if status:
                print(status)
                return
            if any(indata):
                callback.window_samples = np.concatenate((callback.window_samples, indata[:, 0]))
                callback.window_samples = callback.window_samples[len(indata[:, 0]):]
                signal_power = (np.linalg.norm(callback.window_samples, ord=2)**2) / len(callback.window_samples)
                if signal_power < Activ_TH:
                    os.system('cls' if os.name=='nt' else 'clear')
                    print("Closest note: ...")
                    return
                hann_samples = callback.window_samples * HANN_WINDOW
                magnitude_spec = abs(scipy.fftpack.fft(hann_samples)[:len(hann_samples)//2])
                for i in range(int(62/Delta_Frequency)):    
                    magnitude_spec[i] = 0
                for j in range(len(Octav_Bands)-1):
                    ind_start = int(Octav_Bands[j]/Delta_Frequency)
                    ind_end = int(Octav_Bands[j+1]/Delta_Frequency)
                    ind_end = ind_end if len(magnitude_spec) > ind_end else len(magnitude_spec)
                    avg_energy_per_freq = (np.linalg.norm(magnitude_spec[ind_start:ind_end], ord=2)**2) / (ind_end-ind_start)
                    avg_energy_per_freq = avg_energy_per_freq**0.5
                    for i in range(ind_start, ind_end):
                        magnitude_spec[i] = magnitude_spec[i] if magnitude_spec[i] > Backg_Noise*avg_energy_per_freq else 0
                mag_spec_ipol = np.interp(np.arange(0, len(magnitude_spec), 1/NUM_HPS), np.arange(0, len(magnitude_spec)),
                                magnitude_spec)
                mag_spec_ipol = mag_spec_ipol / np.linalg.norm(mag_spec_ipol, ord=2)
                hps_spec = copy.deepcopy(mag_spec_ipol)


                for i in range(NUM_HPS):
                    tmp_hps_spec = np.multiply(hps_spec[:int(np.ceil(len(mag_spec_ipol)/(i+1)))], mag_spec_ipol[::(i+1)])
                    if not any(tmp_hps_spec):
                        break
                    hps_spec = tmp_hps_spec


                
                max_ind = np.argmax(hps_spec)
                max_freq = max_ind * (Sampling_Frequency/Win_Size) / NUM_HPS
                closest_note, closest_pitch = find_closest_note(max_freq)
                max_freq = round(max_freq, 1)
                closest_pitch = round(closest_pitch, 1)
                callback.noteBuffer.insert(0, closest_note)
                callback.noteBuffer.pop()
                os.system('cls' if os.name=='nt' else 'clear')

                if callback.noteBuffer.count(callback.noteBuffer[0]) == len(callback.noteBuffer):
                    print(f"Closest note: {closest_note} {max_freq}/{closest_pitch}")
                    finded = [{closest_note},{max_freq},{closest_pitch}]
                    self.updatesignal_tuner.emit(finded)  # Здесь мы отправляем строку через сигнал
                else:
                    print(f"Closest note: ...")

            else:
                print('no input')
        try:
            print("Starting HPS guitar tuner...")
            with sd.InputStream(channels=1, callback=callback, blocksize=Win_Step, samplerate=Sampling_Frequency):
                while True:
                    time.sleep(0.5)
        except Exception as exc:
            print(str(exc))
        pass
    def stop(self):
        self.is_running = False  # Установите флаг остановки
        self.quit()  # Завершите поток
class MetronomThread(QThread):
    finishsignal_metronom = Signal()
    updatesignal_metronom = Signal(list)
    stop_signal = Signal()  # Сигнал для остановки потока
    change_button_color_signal = Signal(str)

    def __init__(self,BPM,tick,button4):
        super(MetronomThread, self).__init__()
        pygame.mixer.init()
        self.beat_sound = pygame.mixer.Sound("metronome.wav")
        self.accent_sound = pygame.mixer.Sound("metronomeup.wav") 
        
        self.tempo = BPM  # <-------------------------------- бпм
        self.is_running = False
        self.thread = None
        self.bt4 = button4
        try:
            tick_values = tick.split('/')  # Разделяем строку по символу '/'
            if len(tick_values) != 2:
                raise ValueError("tick должен содержать два значения, разделенные '/'")
            self.tick1 = int(tick_values[0])  # Первое число
            self.tick2 = int(tick_values[1])  # Второе число
        except ValueError as e:
            raise ValueError(f"Ошибка при разборе tick: {e}")
        print(self.tick1)
        print(self.tick2)
        self.stop_signal.connect(self.stop_metronome)  # Подключаем сигнал остановки
        
    def run(self):
        self.start_metronome()

    def start_metronome(self):
        if not self.is_running:
            self.is_running = True
            self.is_running = True
            self.run_metronome()

    def stop_metronome(self):
        self.is_running = False
        

    def run_metronome(self):
        while self.is_running:
            # Акцент на начало такта
            self.change_button_color_signal.emit("rgba(56, 255, 46, 10);")
            self.accent_sound.play()

            for _ in range(self.tick1-1):  # <------------------------ такты 
                if not self.is_running:
                    self.change_button_color_signal.emit("rgba(56, 255, 46, 0);")
                    break  # Прерываем цикл, если остановка запрошена
                
                self.beat_sound.play()
                self.change_button_color_signal.emit("rgba(56, 255, 46, 10);")
                
                if(self.tick2 == 8):
                    
                    self.msleep(int(60 / self.tempo / 2 * 1000))# <--------------------- задержка меж тактов x/8
                    
                else:
                     self.msleep(int(60 / self.tempo * 1000)) # <--------------------- задержка меж тактов x/4
                self.change_button_color_signal.emit("rgba(56, 255, 46, 0);")    
if(__name__ == "__main__"):
    app = QApplication(sys.argv)
    window = last_proj()
    window.show()
    sys.exit(app.exec())