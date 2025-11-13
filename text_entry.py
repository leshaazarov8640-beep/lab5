import tkinter as tk
from tkinter import messagebox

def show_text():
    input_text = entry.get()
    if input_text:
        label.config(text=f"Вы ввели: {input_text}")
    else:
        messagebox.showwarning("Внимание", "Введите текст!")

root = tk.Tk()
root.title("Текстовое поле с выводом")
root.geometry("400x150")

entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

button = tk.Button(root, text="Показать текст", command=show_text, font=("Arial", 10))
button.pack(pady=5)

label = tk.Label(root, text="Здесь будет ваш текст", font=("Arial", 10))
label.pack(pady=10)

root.mainloop()