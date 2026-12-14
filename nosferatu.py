import tkinter as tk
window = tk.Tk()
window.title("AI Club")
window.geometry("600x800")
window.config(bg="#761118")

def checkform():
    namemsg = inputname.get()
    agemsg = inputage.get()
    jobmsg = inputjob.get()
    if namemsg == "" or agemsg == "" or jobmsg == "":
        statuslabel.config(text="Заполните все поля!", fg="red")
    else:
        statuslabel.config(text=f"Анкета принята!\n Имя: {namemsg}\n Возраст: {agemsg}\n Область ИИ: {jobmsg}", fg="#79D876")
def clearform():
    inputname.delete(0, tk.END)
    inputage.delete(0, tk.END)
    inputjob.delete(0, tk.END)


AiClublabel = tk.Label(window, text="AI CLUB", font=("Arial", 40, "bold"), fg="#F47070", padx=10, pady=10, bg="#761118")
AiClublabel.pack()
Userformlabel = tk.Label(window, text="Анкета участника", font=("Arial", 16), fg="#FFFFFF", padx=10, bg="#761118")
Userformlabel.pack()

yournamelabel = tk.Label(window, text="Ваше имя", font=("Arial", 14, "bold"), fg="#FFFFFF", padx=10, pady=20, bg="#761118")
yournamelabel.pack()
inputname = tk.Entry(window, width=70)
inputname.pack()

youragelabel = tk.Label(window, text="Ваш возраст", font=("Arial", 14, "bold"), fg="#FFFFFF", padx=10, pady=20, bg="#761118")
youragelabel.pack()
inputage = tk.Entry(window, width=70)
inputage.pack()

yourjoblabel = tk.Label(window, text="Интересующая область ИИ", font=("Arial", 14, "bold"), fg="#FFFFFF", padx=10, pady=20, bg="#761118")
yourjoblabel.pack()
inputjob = tk.Entry(window, width=70)
inputjob.pack()

statuslabel = tk.Label(window, text="Заполните анкету и нажмите кнопку", font=("Arial", 14, "bold"), fg="#E18484", padx=10, pady=10, bg="#A21B24")
statuslabel.pack(pady=20)

sendformbtn = tk.Button(window, text="ОТПРАВИТЬ АНКЕТУ",  font=("Arial", 15, "bold"), fg="white", bg="#DF2837", width=27, height=1, command=checkform)
sendformbtn.pack(pady=10)

clearformbtn = tk.Button(window, text="Отчистить поля",  font=("Arial", 15, "bold"), fg="white", bg="#8B565A", width=27, height=1, command=clearform)
clearformbtn.pack()


window.mainloop()
