# // Импорт класса JOptionPane:
# import javax.swing.JOptionPane;
# 
# // Описание класса InputDialogDemo:
# class InputDialogDemo {
# 	
# 	// Главный метод:
# 	public static void main(String[] args) {
# 		
# 		// Переменная для записи текста:
# 		String text;
# 		
# 		// Отображение диалогового окна с полем ввода:
# 		text = JOptionPane.showInputDialog("Ввведите текст");
# 		
# 		// Отображение диалогового окна с соообщением:
# 		JOptionPane.showMessageDialog(null, "Вы ввели такой текст:\n" + text);
# 	} // Завершение описания метода main()
# 	
# } // Завершение описания класса InputDialogDemo


import tkinter as tk
from tkinter import simpledialog, messagebox

# Создаём основное окно (оно будет скрыто)
root = tk.Tk()
# Скрываем основное окно
root.withdraw()

# Отображаем диалоговое окно с полем ввода
user_input = simpledialog.askstring("Ввод", "Введите текст:")

# Выводим введённые данные
# if user_input:
#     print(f"Вы ввели: {user_input}")
# else:
#     print("Ввод отменён")

# Проверяем, был ли введён текст
if user_input:
    # Показываем введённый текст в новом окне (messagebox)
    messagebox.showinfo("Результат", f"Вы ввели: {user_input}")
else:
    messagebox.showinfo("Результат", "Ввод отменён")

# Уничтожаем основное окно
root.destroy()
