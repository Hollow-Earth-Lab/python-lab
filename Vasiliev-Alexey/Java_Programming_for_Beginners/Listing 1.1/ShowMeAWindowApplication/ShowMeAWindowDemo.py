import tkinter as tk
from tkinter import messagebox

# Создаем главное окно (оно не будет отображаться)
root = tk.Tk()
# Скрываем главное окно
root.withdraw()

# Выводим окно с сообщением
messagebox.showinfo("Заголовок", "Первая программа на Python!")

# Уничтожаем главное окно после закрытия сообщения
root.destroy()