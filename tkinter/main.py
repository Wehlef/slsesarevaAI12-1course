import tkinter as tk
import random as rnd

colors = ["black", "white", "blue", "red", "yellow", "green", "purple"]
window = tk.Tk()
window.config(padx=26, pady=26)
window.config(background="#000000")
window.title("Random Project")
window.geometry("800x600")
window.resizable(height=False, width=False)
hellolabel = tk.Label(window, text="Здесь будет статус приложения", font=("Arial", 26), padx=20, pady=20)
hellolabel.pack(expand=True)
def click1():
    hellolabel.config(text="Кнопка нажата!")
    print("Нажата кнопка 1")
def click2():
    hellolabel.config(text="Кнопка сброса нажата!")
    print("Нажата кнопка 2")
def click3():
    number = rnd.randint(1, 200)
    bg_color = rnd.choice(colors)
    hellolabel.config(text=number)
    window.config(background=bg_color)
    print(f"Кнопка рандом нажата, цвет: {bg_color}, число: {number}")
button1 = tk.Button(window, text="Нажми меня", command=click1)
button1.pack()
button2 = tk.Button(window, text="Нажми нажми для сброса", command=click2)
button2.pack()
button3 = tk.Button(window, text="Кнопка рандом", command=click3)
button3.pack()
window.mainloop()
