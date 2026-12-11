import tkinter as tk 
import datetime

window = tk.Tk()
window.title('random proke')
window.geometry('800x600')
window.config(background="#D6E9DF",)

def click():
    print(f'кнопка была нажата')
    text_label.config(text='кнопка была нажата!')

def show_today():
    date = datetime.date.today()
    print(date)
    day_button.config(text=f'сегодня {date}')

def empty():
    show_today()
    print(f" ")
    day_button.config(text=' ')

label = tk.Label(window, text='пириветики грязнульки')
label.config(background="#90CCBC",
            foreground="white",
            font=("#DD7373", 30, 'bold'),
            padx='25',
            pady='70')
label.pack(padx=10, pady=10)


name = tk.Label(window, text='Миронова Софья')
name.pack(padx=10, pady=10)
name.config(background="#9C78B3",
            foreground="white",
            font=("#6E6E6E", 30, 'bold'),
            padx='25',
            pady='70')

button = tk.Label(window, text='ИИ-11/9')
button.pack(padx=10, pady=10)
button.config(background="#95C59B",
            foreground="white",
            font=("#003C08", 30, 'bold'),
            padx='100',
            pady='70')

text_label = tk.Label(window, text='',
                    foreground='white',
                    background='#95C59B',
                    font=('Times new roman', 30, 'bold'),
                    padx=10,
                    pady=10,
                    width=20)
text_label.pack()

text_button = tk.Button(window, text='нажать',
                        background='pink',
                        font=('Times new roman', 20),
                        padx=10,
                        pady=10,
                        command=click)
text_button.pack(pady=10)

day_button = tk.Button(window, text='',
                        background='pink',
                        font=('Times new roman', 30, 'bold'),
                        padx=10,
                        pady=10,
                        command=show_today)
day_button.pack()

kil_button = tk.Button(window, text='',
                        background='pink',
                        font=('Times new roman', 30, 'bold'),
                        padx=10,
                        pady=10,
                        command=empty)
kil_button.pack()



# root = tk.Tk()
# img = tk.PhotoImage(file='mem.png')
# picture = tk.Label(root, image=img)
# picture.pack()
# button1 = tk.Label(padx=10,
#                     pady=10)





window.mainloop()
