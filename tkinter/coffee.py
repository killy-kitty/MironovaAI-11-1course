import tkinter as tk
import random
import datetime 


window = tk.Tk()
window.title("Кофейня")
window.geometry('1000x1000')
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

drinks = ['американо', 'капучино', 'латте', 'Моккачино', 'раф', 'эспрессо', 'флэт Уайт', 'кофе с молоком', 'какао', 'горячий шоколад', 'черный чай', 'зеленый чай']
clients = ['Алексей', 'Мария', 'Иван', 'Екатерина', 'Дмитрий', 'Ольга', 'Сергей', 'Анна', 'Андрей', 'Татьяна', 'Николай', 'Елена', 'Владимир', 'Юлия', 'Александр', 'Светлана', 'Максим', 'Наталья', 'Михаил', 'Ирина']
current_client = ''
current_drink = ''
selected_drink = ''
current_sugar = ''
selected_sugar = ''

frame_client = tk.Frame(window, background="#ECE9DD", padx=2, pady=2)
frame_client.pack(pady=5)


def on_client_button_click():
    global current_client
    global current_drink
    global selected_drink
    global current_sugar
    global selected_sugar

    if current_client != '':
        print('Пожалуйста, обслужите данного клиента')
        result_label.config(text='Пожалуйста, обслужите данного клиента')
        return

    current_client = random.choice(clients)
    current_drink = random.choice(drinks)
    current_sugar = random.choice(['с сахаром', 'без сахара'])
    selected_drink = ''
    selected_sugar = ''
    print(f'Клиент {current_client} заказал: {current_drink} ({current_sugar})')
    client_label.config(text=f'Клиент {current_client} заказал: {current_drink} ({current_sugar})')
    result_label.config(text='Ждем вашего выбора...')


client_button = tk.Button(frame_client, text='Новый клиент',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 14, 'bold'),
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
                    font=('Times new roman', 26, 'bold'),
                    padx=10, pady=10)
text_label.pack(padx=10, pady=10)


# --------------------------- Ряд 1 ---------------------------

frame_buttons1 = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_buttons1.pack(padx=10, pady=2)


def select_drink(drink_name, display_name):
    global selected_drink
    selected_drink = ''
    if current_client == '':
        print("Пожалуйста, дождитесь клиента перед выбором напитка")
        result_label.config(text="Пожалуйста, дождитесь клиента перед выбором напитка")
        return
    if current_drink != drink_name:
        print(f"Клиент {current_client} заказал {current_drink}. Пожалуйста, выберите {current_drink}.")
        result_label.config(text=f"Клиент {current_client} заказал {current_drink}. Пожалуйста, выберите {current_drink}.")
        return
    selected_drink = current_drink
    print(f"Вы выбрали {display_name}")
    result_label.config(text=f"Вы выбрали {display_name}")


def on_americano_click():
    select_drink('американо', 'Американо')

americano_button = tk.Button(frame_buttons1, text='Американо', 
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_americano_click)
americano_button.pack(side=tk.LEFT, padx=5)

def on_cappuccino_click():
    select_drink('капучино', 'Капучино')

capuccino_button = tk.Button(frame_buttons1, text='Капучино',
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_cappuccino_click)
capuccino_button.pack(side=tk.LEFT, padx=5)


def on_latte_click():
    select_drink('латте', 'Латте')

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
    select_drink('Моккачино', 'Моккачино')

mochaccino_button = tk.Button(frame_buttons2, text='Моккачино',
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_mochaccino_click)
mochaccino_button.pack(side=tk.LEFT, padx=5,pady=5)


def on_espresso_click():
    select_drink('эспрессо', 'Эспрессо')

espresso_button = tk.Button(frame_buttons2, text='Эспрессо',
                            background="#BEA586", foreground="#291C05", 
                            font=('Times new roman', 20),
                            padx=10,  pady=10, width=12,
                            command=on_espresso_click)
espresso_button.pack(side=tk.RIGHT, padx=5,pady=5)

def on_raf_click():
    select_drink('раф', 'раф')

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
    select_drink('флэт уайт', 'Флэт Уайт')

flat_white_button = tk.Button(frame_buttons3, text='Флэт Уайт',
                            background='#BEA586', foreground='#291C05',
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_flat_white_click)
flat_white_button.pack(side=tk.LEFT, padx=5)

def on_coffee_milk_click():
    select_drink('кофе с молоком', 'Кофе с молоком')
    
coffee_milk_button = tk.Button(frame_buttons3, text='Кофе с молоком',
                            background='#BEA586', foreground="#291C05",
                            font=('Times new roman', 20),
                            padx=10, pady=10, width=12,
                            command=on_coffee_milk_click)
coffee_milk_button.pack(side=tk.LEFT, padx=5)


def on_kakao_click():
    select_drink('какао', 'Какао')



kakao_button = tk.Button(frame_buttons3, text='Какао',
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
    select_drink('горячий шоколад', 'Горячий шоколад')



hotchokolate_button = tk.Button(frame_buttons4, text='Горячий шоколад',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_hotchokolate_click)
hotchokolate_button.pack(side=tk.LEFT, padx=5)


def on_blacktea_click():
    select_drink('черный чай', 'Черный чай')



blakctea_button = tk.Button(frame_buttons4, text='Черный чай',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_blacktea_click)
blakctea_button.pack(side=tk.LEFT, padx=5)


def on_tea_click():
    select_drink('зеленый чай', 'Зеленый чай')



tea_button = tk.Button(frame_buttons4, text='Зеленый чай ',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20),
                        padx=10, pady=10, width=12,
                        command=on_tea_click)
tea_button.pack(side=tk.RIGHT, padx=5)

# --------------------------- Сахар ---------------------------

frame_sugar = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_sugar.pack(padx=10, pady=2)

sugar_label = tk.Label(frame_sugar, text='Пожелание клиента по сахару:',
                       foreground='#462E02', background="#ECE9DD",
                       font=('Times new roman', 18, 'bold'),
                       padx=10, pady=5)
sugar_label.pack(side=tk.LEFT, padx=5)


def select_sugar(sugar_choice):
    global selected_drink
    global selected_sugar
    selected_sugar = ''
    if current_client == '':
        print("Пожалуйста, дождитесь клиента перед выбором сахара")
        result_label.config(text='Пожалуйста, дождитесь клиента перед выбором сахара')
        return
    if current_sugar != sugar_choice:
        print(f'Клиент просит {current_sugar}. Выберите правильно.')
        result_label.config(
            text=f'Клиент просит {current_sugar}. Выберите правильно.')
        return
    selected_sugar = current_sugar
    print(f'Вы выбрали: {selected_drink}, {current_sugar}')
    result_label.config(text=f'Вы выбрали: {selected_drink}, {current_sugar}')


def on_sugar_click():
    select_sugar('с сахаром')


sugar_button = tk.Button(frame_sugar, text='С сахаром',
                         background='#664F35', foreground="#ECE9DD",
                         font=('Times new roman', 16),
                         padx=10, pady=8,
                         command=on_sugar_click)
sugar_button.pack(side=tk.LEFT, padx=5)


def on_no_sugar_click():
    select_sugar('без сахара')


no_sugar_button = tk.Button(frame_sugar, text='Без сахара',
                            background='#664F35', foreground="#ECE9DD",
                            font=('Times new roman', 16),
                            padx=10, pady=8,
                            command=on_no_sugar_click)
no_sugar_button.pack(side=tk.LEFT, padx=5)

# --------------------------- Результат ---------------------------

frame_label = tk.Frame(window, background="#462E02", padx=2, pady=2)
frame_label.pack(padx=20, pady=10)

result_label = tk.Label(frame_label, text='Ждем вашего выбора...',
                        background="bisque", foreground="#462E02",
                        font=('Times new roman', 20, 'bold'),
                        padx=10, pady=10)
result_label.pack()

# --------------------------- ряд 5 ---------------------------

frame_buttons5 = tk.Frame(window, background="#ECE9DD", padx=1, pady=1)
frame_buttons5.pack(padx=5, pady=2)


def on_activate_click():
    global selected_drink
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

    elif selected_drink != current_drink:
        print('Пожалуйста, выберите заказанный напиток перед началом приготовления')
        result_label.config(text='Пожалуйста, выберите заказанный напиток перед началом приготовления')

    elif selected_sugar != current_sugar:
        print('Пожалуйста, выберите пожелание клиента по сахару')
        result_label.config(text='Пожалуйста, выберите пожелание клиента по сахару')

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
    global current_client
    global current_drink
    global selected_drink
    global current_sugar
    global selected_sugar
    
    print("Сброс выбора")
    result_label.config(text="Ждем вашего выбора...")
    cheque_label.config(text="")
    client_label.config(text="Нету клиента")
    current_client = ""
    current_drink = ""
    selected_drink = ""
    current_sugar = ""
    selected_sugar = ""

reset_button = tk.Button(frame_buttons5, text='Сброс всего выбора',
                        background="#BEA586", foreground="#291C05",
                        font=('Times new roman', 20, 'bold'),
                        padx=6, pady=10,
                        command=on_reset_click)
reset_button.pack(side=tk.LEFT, padx=5)

def on_order_click():

    global current_client
    global current_drink
    global selected_drink
    global current_sugar
    global selected_sugar

    print("Выдача заказа")
    if current_client == '':
        print('Пожалуйста, дождитесь клиента перед выдачей заказа')
        result_label.config(text='Пожалуйста, дождитесь клиента перед выдачей заказа')
        return

    if selected_drink != current_drink:
        print('Пожалуйста, выберите заказанный напиток и приготовьте его')
        result_label.config(text='Пожалуйста, выберите заказанный напиток и приготовьте его')
        return

    if selected_sugar != current_sugar:
        print('Пожалуйста, выберите пожелание клиента по сахару')
        result_label.config(text='Пожалуйста, выберите пожелание клиента по сахару')
        return

    if result_label.cget("text") != 'Ваш напиток готов!':
        print('Сначала приготовьте напиток')
        result_label.config(text='Сначала приготовьте напиток')
        return

    print("Выдача заказа")
    result_label.config(text="Спасибо за заказ!")

    now = datetime.datetime.now()
    date_str = now.strftime("%d.%m.%Y")
    time_str = now.strftime("%H.%M")

    print('===== Чек =====')
    print(f'Клиент: {current_client}')
    print(f'Кофе выдан: {current_drink}')
    print(f'{current_sugar}')
    print(f'Дата: {date_str}')
    print(f'Время: {time_str}')
    cheque_label.config(text=f'===== Чек =====\n'
                        f'Клиент: {current_client}\n'
                        f'Кофе выдан: {current_drink}\n'
                        f'{current_sugar}\n'
                        f'Дата: {date_str}\n'
                        f'Время: {time_str}\n'
                        f'=== Спасибо! ===')
    client_label.config(text='Нету клиента')
    current_client = ''
    current_drink = ''
    selected_drink = ''
    current_sugar = ''
    selected_sugar = ''

order_button = tk.Button(frame_buttons5, text='Выдать заказ',
                            background="#BEA586", foreground="#291C05",
                            font=('Times new roman', 20, 'bold'),
                            padx=30, pady=10,
                            command=on_order_click)
order_button.pack(side=tk.RIGHT, padx=5)

# --------------------------- чек ---------------------------


cheque_label = tk.Label(window, text='',
                        background='#ECE9DD',  foreground="#291C05",
                        font=('Times new roman', 20, 'bold'),
                        padx=10, pady=10)
cheque_label.pack(padx=5)




window.mainloop()