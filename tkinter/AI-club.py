import tkinter as tk



window = tk.Tk()
window.title('AI CLUB')
window.geometry('600x600')
window.config(background="#212133")


# ------------------------ Заголовок ------------------------

label_title = tk.Label(window, text="AI CLUB",
                        background="#151525", foreground="#3A4880",
                        font=("Arial", 28, "bold"))
label_title.pack(pady=5)

label_register = tk.Label(window, text="Анкета участника",
                        background="#151525",foreground="white",
                        font=("Arial", 14),)
label_register.pack(padx=5, pady=5)



# ------------------------ Ввод информации ------------------------

label_user = tk.Label(window, text="Введите имя пользователя",
                        background="#212133", foreground="white",
                        font=("Arial", 10))
label_user.pack(padx=5, pady=5)


user_name = tk.Entry(window, background="#2C2C3A", foreground="white", width=70)
user_name.pack(pady=5)


label_age = tk.Label(window, text="Введите ваш возраст",
                        background="#212133", foreground="white",
                        font=("Arial", 10))
label_age.pack(padx=5, pady=5)

age = tk.Entry(window, background="#2C2C3A", foreground="white", width=70)
age.pack(pady=5)

label_ai = tk.Label(window, text="Введите интересующую область AI",
                        background="#212133", foreground="white",
                        font=("Arial", 10),)
label_ai.pack(pady=5)

label3 = tk.Entry(window, width=70, background="#2C2C3A", foreground="white")
label3.pack(pady=5)



# ------------------------ Итог ввода ------------------------

label4 = tk.Label(window, text="Заполните анекту и нажмите кнопку",
                    background="#243B61", foreground="#A1B7F5",
                    font=("Arial", 10),
                    width= 30, height= 3)
label4.pack(pady=10)



# ------------------------ Кнопки ------------------------

def result():
    username = user_name.get()
    age_input = age.get()
    ai_input = label3.get()
    if username and age_input and ai_input:
        label4.config(text=f"АНКЕТА ПРИНЯТА! \nВаше имя: {username} \nВаш возраст: {age_input} \nИнтересующая область AI: {ai_input}",
                        background="#0F0F29", foreground="#9AB9D7",
                        height= 5)
    else:
        label4.config(text="Заполните все поля!",
                        background="#12122D", foreground="#8C403E")


send_button = tk.Button(window, text="ОТПРАВИТЬ АНКЕТУ",
                        background="#4D68F0", foreground="white",
                        font=("Arial", 12),
                        width=35,
                        command=result)
send_button.pack(pady=5)



def reset():
    user_name.delete(0, tk.END)
    age.delete(0, tk.END)
    label3.delete(0, tk.END)
    label4.config(text="Заполните анекту и нажмите кнопку",
                    background="#243B61", foreground="#A1B7F5",
                    font=("Arial", 10),
                    width= 30, height=3,)

reset_button = tk.Button(window, text="Очистить поля",
                        background="#2C2C3A", foreground="white", 
                        font=("Arial", 12),
                        width= 35,
                        command=reset)
reset_button.pack(padx=5, pady=5)


window.mainloop()