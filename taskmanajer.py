

import PyQt5 
import json
import os
from pygame import mixer, mixer_music
import time
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QMainWindow, QLabel, QLineEdit, QPushButton, QVBoxLayout, QTabWidget, QListWidget
from PyQt5.QtCore import QTime, QTimer, Qt




class Task_manager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()


    def initUI(self):
        self.setWindowTitle("Python Task Manager")
        self.tasks = []
        self.complete_tasks = []
        self.completed_num = 0
        mixer.init()
        self.playlist = ["my_music.mp3"]
        self.song_index = 0
        mixer.music.load(self.playlist[self.song_index])
        self.music_checker = QTimer(self)
        self.music_checker.setInterval(250)
        self.music_checker.timeout.connect(self.check_music)

        self.tabs = QTabWidget()
        self.readme_tab = QWidget()
        self.add_task_tab = QWidget()
        self.focus_timer_tab = QWidget()
        self.todo_tab = QWidget()
        self.dashboard_tab = QWidget()
        self.completed_tab = QWidget()


        self.tabs.addTab(self.readme_tab, "READ ME📖")
        self.tabs.addTab(self.dashboard_tab, "Dashboard🏠")
        self.tabs.addTab(self.add_task_tab, "Add Tasks➕")
        self.tabs.addTab(self.todo_tab, "To-Do🗂️")
        self.tabs.addTab(self.focus_timer_tab, "Focus Timer🧠")
        self.tabs.addTab(self.completed_tab, "COMPLETED✅")
        self.setCentralWidget(self.tabs)

        #read me tab
        self.read_label = QLabel("WELCOME TO THE FOCUS APP", self.readme_tab)
        self.read2 = QLabel("This app is very self\n explanitory but you can add,\nremove and complete tasks as a way to stay productive\n along with a built in pomodoro style\n clock for anything you might want", self.readme_tab)
        vbox7 = QVBoxLayout(self.readme_tab)
        vbox7.addWidget(self.read_label)
        vbox7.addWidget(self.read2)
        self.read_label.setAlignment(Qt.AlignCenter)
        self.read2.setAlignment(Qt.AlignCenter)
        self.read_label.setStyleSheet("font-size: 25px;")
        self.read2.setStyleSheet("font-size: 25px;")

        #add_task_tab
        self.task_label = QLabel("Enter a Task:", self.add_task_tab)
        self.task_label.setStyleSheet("font-size: 25px;")
        self.enter_task_line = QLineEdit(self.add_task_tab)
        self.add_button = QPushButton("ADD TASK")
        vbox1 = QVBoxLayout(self.add_task_tab)
        vbox1.addWidget(self.task_label)
        vbox1.addWidget(self.enter_task_line)
        vbox1.addWidget(self.add_button)
        self.task_label.setAlignment(Qt.AlignCenter)
        self.add_button.clicked.connect(self.add_task)
        #-------------------------------------------------------------
        #dashboard_tab
        self.dashboardtodo_list = QListWidget(self.dashboard_tab)
        self.completed_num_label = QLabel(f"Number of Tasks Complete:{self.completed_num}", self.dashboard_tab)
        self.to_do_list_dash = QLabel("on the agenda for today 👉:", self.dashboard_tab)
        self.welcome_label = QLabel("WELCOME TO PYTHON FOCUS APP", self.dashboard_tab)
        self.welcome_label.setStyleSheet("font-size: 20px;")
        self.to_do_list_dash.setStyleSheet("font-size: 10px;")
        vbox5 = QVBoxLayout(self.dashboard_tab)
        vbox5.addWidget(self.welcome_label)
        vbox5.addWidget(self.to_do_list_dash)
        vbox5.addWidget(self.dashboardtodo_list)
        vbox5.addWidget(self.completed_num_label)
        self.completed_num_label.setAlignment(Qt.AlignCenter)
        self.to_do_list_dash.setAlignment(Qt.AlignCenter)
        self.welcome_label.setAlignment(Qt.AlignCenter)
        #-------------------------------------------------------------
        #to-do_tab
        self.todo_list = QListWidget(self.todo_tab)
        self.complete_button = QPushButton("Select Task to Complete")
        self.remove_button = QPushButton("Select Task to Remove")
        vbox2 = QVBoxLayout(self.todo_tab)
        vbox2.addWidget(self.remove_button)
        vbox2.addWidget(self.complete_button)
        vbox2.addWidget(self.todo_list)
        self.remove_button.clicked.connect(self.remove_task)
        self.complete_button.clicked.connect(self.complete_task)
        #-------------------------------------------------------------
        #focus_timer_tab
        self.start_time_button = QPushButton("Start", self.focus_timer_tab)
        self.mode_status = QLabel("Time to focus", self.focus_timer_tab)
        self.pause_time = QPushButton("Stop", self.focus_timer_tab)
        self.timer_label = QLabel("00:00:00", self.focus_timer_tab)
        self.reset_button = QPushButton("Reset", self.focus_timer_tab)
        self.timer_label.setStyleSheet("font-size: 50px;")
        self.mode_status.setStyleSheet("font-size: 20px;")
        vbox3 = QVBoxLayout(self.focus_timer_tab)
        vbox3.addWidget(self.mode_status)
        vbox3.addWidget(self.timer_label)
        vbox3.addWidget(self.start_time_button)
        vbox3.addWidget(self.pause_time)
        vbox3.addWidget(self.reset_button)
        self.mode_status.setAlignment(Qt.AlignCenter)
        self.timer_label.setAlignment(Qt.AlignCenter)
        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.reset_button.clicked.connect(self.reset_clock)
        self.start_time_button.clicked.connect(self.start_time)
        self.pause_time.clicked.connect(self.stop_time)
        self.timer.timeout.connect(self.update_clock)
        self.elapsed_seconds = 0
        self.time_mode = "focus"
        #-------------------------------------------------------------
        #completed tab
        self.completed_list = QListWidget(self.completed_tab)
        self.complete_label = QLabel("COMPLETED TASKS:")
        self.clear_button = QPushButton("CLEAR", self.completed_tab)
        self.complete_label.setStyleSheet("font-size: 20px;")
        vbox6 = QVBoxLayout(self.completed_tab)
        vbox6.addWidget(self.complete_label)
        vbox6.addWidget(self.completed_list)
        vbox6.addWidget(self.clear_button)
        self.complete_label.setAlignment(Qt.AlignCenter)
        self.clear_button.clicked.connect(self.clear)
        self.load_data()


    def save_data(self):
        data = {"tasks": self.tasks,
                "completed_tasks": self.complete_tasks,
                "completed_num": self.completed_num
                }
        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)


    def load_data(self):
        try:
            with open("data.json", "r") as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}
        self.tasks = data.get("tasks", [])
        self.complete_tasks = data.get("completed_tasks", [])
        self.completed_num = len(self.complete_tasks)

        for task in self.tasks:
            self.todo_list.addItem(task)
            self.dashboardtodo_list.addItem(task)
        for task in self.complete_tasks:
            self.completed_list.addItem(task)
        self.completed_num = data.get("completed_num", len(self.complete_tasks))
        self.completed_num_label.setText(
            f"Number of Tasks Completed: {self.completed_num}"
        )


    def add_task(self):
        task_text = self.enter_task_line.text()
        if not task_text.strip():
            return("invalid")
        self.tasks.append(task_text)
        self.enter_task_line.clear()
        self.todo_list.addItem(task_text)
        self.dashboardtodo_list.addItem(task_text)
        self.save_data()


    def remove_task(self):
        self.selected_task = self.dashboardtodo_list.currentRow()
        self.selected_task = self.todo_list.currentRow()
        if not self.selected_task == -1:
            self.todo_list.takeItem(self.selected_task)
            self.dashboardtodo_list.takeItem(self.selected_task)
            self.tasks.pop(self.selected_task)
            self.save_data()
            

    def complete_task(self):
        self.selected_task2 = self.todo_list.currentRow()
        if not self.selected_task2 == -1:
            task_name = self.tasks[self.selected_task2]
            self.complete_tasks.append(task_name)
            self.tasks.pop(self.selected_task2)
            self.todo_list.takeItem(self.selected_task2)
            self.dashboardtodo_list.takeItem(self.selected_task2)
            self.completed_list.addItem(task_name)
            self.completed_num += 1
            self.completed_num_label.setText(f"Number of Tasks Completed: {self.completed_num}")
            self.save_data()

    def clear(self):
        self.completed_list.clear()
        self.complete_tasks.clear()
        self.save_data()


    def start_time(self):
        self.start_focus()

    def stop_time(self):
        self.timer.stop()
        mixer.music.stop()

    def update_clock(self):
        self.elapsed_seconds += 1
        minutes, seconds = divmod(self.elapsed_seconds, 60)
        time_text = f"{minutes:02d}:{seconds:02d}"
        self.timer_label.setText(time_text)
        if self.time_mode == "focus":
            if self.elapsed_seconds >= 1500: #1500
                self.start_break()
        elif self.time_mode == "break":
            if self.elapsed_seconds >= 300: #300
                self.start_focus()

    def reset_clock(self):
        self.timer.stop()
        self.timer_label.setText(str(0))
        self.elapsed_seconds = 0
        mixer.music.stop()

    def start_focus(self):
        self.mode_status.setText("Time to focus🎯 ")
        self.time_mode = "focus"
        self.elapsed_seconds = 0
        self.timer.start()
        mixer.music.stop()

    def start_break(self):
        self.mode_status.setText("Time for a break🏆")
        self.time_mode = "break"
        self.elapsed_seconds = 0
        self.timer.start()
        mixer.music.play()

    def check_music(self):
        if not mixer.music.get_busy():
            self.song_index += 1
            mixer.music.play()







if __name__ == "__main__":
    app = QApplication(sys.argv)
    task = Task_manager()
    task.show()
    sys.exit(app.exec_())