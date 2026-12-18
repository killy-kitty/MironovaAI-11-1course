import tkinter as tk
import random
import datetime as dt


window = tk.Tk()
window.title("Кофейня")
window.geometry('1000x900')
window.config(background="#ECE9DD")

# --------------------------- Заголовок ---------------------------

frame_title_label = tk.Frame(window, background="#462E02", padx=2, pady=2)
frame_title_label.pack(pady=10)

title_label = tk.Label(frame_title_label, text='Добро пожаловать в кофейню!',
                        font=('Arial', 30, 'bold'),
                        background="bisque", foreground="#462E02",
                        padx=10, pady=10)
title_label.pack()


# --------------------------- Клиент ---------------------------

drinks = ['американо', 'капучино', 'латте', 'моккачино', 'раф', 'эспрессо', 'флэт Уайт', 'кофе с молоком', 'какао', 'горячий шоколад', 'черный чай', 'зеленый чай']
clients = ['Алексей', 'Мария', 'Иван', 'Екатерина', 'Дмитрий', 'Ольга', 'Сергей', 'Анна', 'Андрей', 'Татьяна', 'Николай', 'Елена', 'Владимир', 'Юлия', 'Александр', 'Светлана', 'Максим', 'Наталья', 'Михаил', 'Ирина']

frame_client = tk.Frame(window, background="#ECE9DD", padx=2, pady=2)
frame_client.pack(pady=5)


def on_client_button_click():
    name = random.choice(clients)
    drink = random.choice(drinks)
    print(f'Клиент {name} заказал: {drink}')
    client_label.config(text=f'Клиент {name} заказал: {drink}')


client_button = tk.Button(frame_client, text='Новый клиент',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 16, 'bold'),
                        padx=10, pady=5,
                        command=on_client_button_click)
client_button.pack(side=tk.LEFT, padx=5)


client_label = tk.Label(frame_client, text='Нету клиента',
                        background="#ECE9DD", foreground="#462E02",
                        font=('Times new roman', 16, 'bold'),
                        padx=10, pady=10)
client_label.pack(side=tk.RIGHT, padx=5)


# --------------------------- Второй заголовок ---------------------------

text_label = tk.Label(window, text='Выберите напиток:',
                    foreground='#ECE9DD', background="#664F35",
                    font=('Times new roman', 30, 'bold'),
                    padx=10, pady=10)
text_label.pack(padx=10, pady=10)


# --------------------------- Ряд 1 ---------------------------

frame_buttons1 = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_buttons1.pack(padx=10, pady=2)


def on_americano_click():
    print("Вы выбрали Американо")
    result_label.config(text="Вы выбрали Американо")

americano_button = tk.Button(frame_buttons1, text='Американо', 
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_americano_click)
americano_button.pack(side=tk.LEFT, padx=5)

def on_cappuccino_click():
    print("Вы выбрали Капучино")
    result_label.config(text="Вы выбрали Капучино")

capuccino_button = tk.Button(frame_buttons1, text='Капучино',
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_cappuccino_click)
capuccino_button.pack(side=tk.LEFT, padx=5)


def on_latte_click():
    print("Вы выбрали Латте")
    result_label.config(text="Вы выбрали Латте")

latte_button = tk.Button(frame_buttons1, text='Латте',
                        background="#BEA586", foreground="#291C05", 
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_latte_click)
latte_button.pack(side=tk.RIGHT, padx=5)



# --------------------------- Ряд 2 ---------------------------

frame_buttons2 = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_buttons2.pack(padx=10, pady=2)

def on_mochaccino_click():
    print("Вы выбрали Моккачино")
    result_label.config(text="Вы выбрали Моккачино")

mochaccino_button = tk.Button(frame_buttons2, text='Моккачино',
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_mochaccino_click)
mochaccino_button.pack(side=tk.LEFT, padx=5,pady=5)


def on_espresso_click():
    print("Вы выбрали Эспрессо")
    result_label.config(text="Вы выбрали Эспрессо")

espresso_button = tk.Button(frame_buttons2, text='Эспрессо',
                            background="#BEA586", foreground="#291C05", 
                            font=('Times new roman', 20),
                            padx=10,  pady=10, width=12,
                            command=on_espresso_click)
espresso_button.pack(side=tk.RIGHT, padx=5,pady=5)

def on_raf_click():
    print("Вы выбрали раф")
    result_label.config(text="Вы выбрали раф")

raf_button = tk.Button(frame_buttons2, text='Раф',
                    background='#BEA586', foreground="#291C05",
                    font=('Times new roman', 20),
                    padx=10, pady=10, width=12, 
                    command=on_raf_click)
raf_button.pack(side=tk.LEFT, padx=5)




# --------------------------- Ряд 3 ---------------------------

frame_buttons3 = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_buttons3.pack(padx=10, pady=2)

def on_flat_white_click():
    print("Вы выбрали Флэт Уайт")
    result_label.config(text="Вы выбрали Флэт Уайт")

flat_white_button = tk.Button(frame_buttons3, text='Флэт Уайт',
                            background='#BEA586', foreground='#291C05',
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_flat_white_click)
flat_white_button.pack(side=tk.LEFT, padx=5)

def on_coffee_milk_click():
    
    print("Вы выбрали Кофе с молоком")
    result_label.config(text="Вы выбрали Кофе с молоком")
    
coffee_milk_button = tk.Button(frame_buttons3, text='Кофе с молоком',
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_coffee_milk_click)
coffee_milk_button.pack(side=tk.LEFT, padx=5)


def on_kakao_click():
    print("Вы выбрали Какао")
    result_label.config(text="Вы выбрали Какао")



kakao_button = tk.Button(frame_buttons3, text='Какао ',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_kakao_click)
kakao_button.pack(side=tk.RIGHT, padx=5)


# --------------------------- Ряд 4 ---------------------------

frame_buttons4 = tk.Frame(window, background="#ECE9DD",
padx=1, pady=1)
frame_buttons4.pack(padx=10, pady=2)


def on_hotchokolate_click():
    print("Вы выбрали Горячий шоколад")
    result_label.config(text="Вы выбрали Горячий шоколад")



hotchokolate_button = tk.Button(frame_buttons4, text='Горячий шоколад',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_hotchokolate_click)
hotchokolate_button.pack(side=tk.LEFT, padx=5)


def on_blacktea_click():
    print("Вы выбрали Черный чай")
    result_label.config(text="Вы выбрали Черный чай")



blakctea_button = tk.Button(frame_buttons4, text='Черный чай ',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_blacktea_click)
blakctea_button.pack(side=tk.LEFT, padx=5)


def on_tea_click():
    print("Вы выбрали Зеленый чай")
    result_label.config(text="Вы выбрали Зеленый чай")



tea_button = tk.Button(frame_buttons4, text='Зеленый чай ',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_tea_click)
tea_button.pack(side=tk.RIGHT, padx=5)

# --------------------------- Результат ---------------------------

frame_label = tk.Frame(window, background="#462E02", padx=2, pady=2)
frame_label.pack(padx=20, pady=20)

result_label = tk.Label(frame_label, text='Ждем вашего выбора...',
                        background="bisque", foreground="#462E02",
                        font=('Times new roman', 20, 'bold'),
                        padx=10, pady=10)
result_label.pack()

# --------------------------- ряд 5 ---------------------------

frame_buttons5 = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_buttons5.pack(padx=5, pady=2)


def on_activate_click():
    current_text = result_label.cget("text")
    client_text = client_label.cget("text")
    if client_text == 'Нету клиента':
        print('Пожалуйста, дождитесь клиента перед началом приготовления')
        result_label.config(text='Пожалуйста, дождитесь клиента перед началом приготовления')
        return

    if current_text == 'Ждем вашего выбора...':
        print('Пожалуйста, выберите напиток перед началом приготовления')
        result_label.config(text='Пожалуйста, выберите напиток перед началом приготовления')

    elif current_text == 'Пожалуйста, выберите напиток перед началом приготовления':
        print('Пожалуйста, выберите напиток перед началом приготовления')
        result_label.config(text='Пожалуйста, выберите напиток перед началом приготовления')

    elif current_text == 'Пожалуйста, дождитесь клиента перед началом приготовления':
        print('Пожалуйста, выберите напиток перед началом приготовления')
        result_label.config(text='Пожалуйста, выберите напиток перед началом приготовления')

    elif current_text == 'Ваш напиток готов!':
        print('Дождитесь нового клиента перед началом приготовления')
        result_label.config(text='Дождитесь нового клиента перед началом приготовления')

    elif current_text == 'Дождитесь нового клиента перед началом приготовления':
            print('Дождитесь нового клиента перед началом приготовления')
            result_label.config(text='Дождитесь нового клиента перед началом приготовления')

    else:
        print("Начинаем готовить выбранный напиток")
        result_label.config(text="Готовим ваш напиток...", foreground='#462E02')
        activate_button.config(state=tk.DISABLED)
        window.after(2000, finish_cooking)


def finish_cooking():
    print('Ваш напиток готов!')
    result_label.config(text='Ваш напиток готов!')
    activate_button.config(state=tk.NORMAL)


activate_button = tk.Button(frame_buttons5, text='начать готовить ',
                            background="#BEA586", foreground="#291C05",
                            font=('Times new roman', 20, 'bold'),
                            padx=10, pady=10,
                            command=on_activate_click)
activate_button.pack(side=tk.LEFT, padx=5)

def on_reset_click():
    print("Сброс выбора")
    result_label.config(text="Ждем вашего выбора...")

reset_button = tk.Button(frame_buttons5, text='сбросить выбор',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20, 'bold'),
                        padx=10, pady=10,
                        command=on_reset_click)
reset_button.pack(side=tk.LEFT, padx=5)

def on_order_click():
    print("Выдача заказа")
    result_label.config(text="Спасибо за заказ!")

    global name 
    now = dt.now()
    client = random.randint()
    print('===== Чек =====')
    print(f'Клиент: ')
    print(f'Кофе выдан:')
    print(f'Дата: {now.strftime('%d.%m.%Y')}')
    print(f'Время: {now.strftime('%H.%M')}')


order_button = tk.Button(frame_buttons5, text='Выдать заказ',
                            background="#BEA586", foreground="#291C05",
                            font=('Times new roman', 20, 'bold'),
                            padx=10, pady=10,
                            command=on_order_click)
order_button.pack(side=tk.RIGHT, padx=5)

# --------------------------- чек ---------------------------

# def cheque():
#     global name 
#     now = dt.now(name)
#     print('===== Чек =====')

#     print(f'Клиент: {name}')
#     print(f'Кофе выдан:')
#     print(f'Дата: {now.strftime('%d.%m.%Y')}')
#     print(f'Время: {now.strftime('%H.%M')}')


cheque_label = tk.Label(window, text='',
                        background='#ECE9DD',  foreground="#291C05",
                        font=('Times new roman', 20, 'bold'),
                        padx=10, pady=10)
cheque_label.pack(padx=5)




window.mainloop()