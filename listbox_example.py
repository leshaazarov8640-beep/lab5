import tkinter as tk
from tkinter import messagebox

def show_selection():
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        item = listbox.get(index)
        label.config(text=f"Выбрано: {item}")
    else:
        messagebox.showinfo("Информация", "Выберите элемент из списка")

root = tk.Tk()
root.title("Listbox пример")
root.geometry("400x300")

listbox = tk.Listbox(root, font=("Arial", 12), height=6)
items = ["Яблоко", "Банан", "Апельсин", "Груша", "Киви", "Манго"]
for item in items:
    listbox.insert(tk.END, item)
listbox.pack(pady=10)

button = tk.Button(root, text="Показать выбор", command=show_selection, font=("Arial", 10))
button.pack(pady=5)

label = tk.Label(root, text="Выберите элемент из списка", font=("Arial", 10))
label.pack(pady=10)

root.mainloop()