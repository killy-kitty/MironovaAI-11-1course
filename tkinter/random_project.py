import tkinter as tk
import random

window = tk.Tk()
window.title('random project')
window.geometry('800x600')
window.config(background="#000000")
window.resizable(width=False, height=False)

def click():
    print(f'кнопка была нажата')
    text_label.config(text='кнопка была нажата!')

def empty():
    print(f"Строка очищена")
    text_label.config(text=' ')

def randoms():
    random_number = random.randint(1, 200)
    print(f'Рандомайзер запущенБ выпало число: {random_number}')
    number_label.config(text=(random_number))
    colors = ['black','white',"#2A202D","#122D27","#3C3036","#282436","#51303E", "#4D4D4D"]
    random_color =  random.choice(colors)
    print(f'выпал цвет: {random_color}')
    window.config(background=random_color)
    frame_buttons.config(background=random_color)


label = tk.Label(window, text='random project')
label.config(background="#645A93",
            foreground="white",
            font=("Arial", 26),
            padx='25',
            pady='10')
label.pack(padx=10, pady=10)


text_label = tk.Label(window, text='Текст',
                    foreground='white',
                    background="#383250",
                    font=('Times new roman', 30),
                    padx=50,
                    pady=10,
                    width=20)
text_label.pack()

frame_buttons = tk.Frame(window, background="#000000", padx=2, pady=2)
frame_buttons.pack(pady=10)

text_button = tk.Button(frame_buttons, text='нажать',
                        background="#645A93",
                        font=('Times new roman', 20, 'bold'),
                        padx=20,
                        pady=10,
                        command=click)
text_button.pack(side=tk.LEFT, pady=10)


kill_button = tk.Button(frame_buttons, text='сбросить',
                        background='#645A93',
                        font=('Times new roman', 20, 'bold'),
                        padx=10,
                        pady=10,
                        command=empty)
kill_button.pack(side=tk.RIGHT, pady=10)

number_label = tk.Label(window, text='Рандомное число',
                    foreground='white',
                    background="#383250",
                    font=('Times new roman', 30),
                    padx=50,
                    pady=10,
                    width=20)
number_label.pack()

killr_button = tk.Button(window, text='Рандомайзер',
                        background='#645A93',
                        font=('Times new roman', 20, 'bold'),
                        padx=10,
                        pady=10,
                        command=randoms)
killr_button.pack()


window.mainloop()
