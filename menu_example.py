import tkinter as tk
from tkinter import messagebox

def exit_app():
    if messagebox.askokcancel("Выход", "Вы уверены, что хотите выйти?"):
        root.destroy()

def about():
    messagebox.showinfo("О программе", "Пример программы с меню\nВерсия 1.0")

root = tk.Tk()
root.title("Окно с меню")
root.geometry("400x300")

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Новый")
file_menu.add_command(label="Открыть")
file_menu.add_separator()
file_menu.add_command(label="Выход", command=exit_app)
menu_bar.add_cascade(label="File", menu=file_menu)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="О программе", command=about)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

label = tk.Label(root, text="Программа с меню File→Exit", font=("Arial", 14), pady=20)
label.pack()

root.mainloop()