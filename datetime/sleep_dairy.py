import datetime
def show_menu():
    print('-----------------------')
    print('======SLEEP DAIRY======')
    print('-----------------------')
    print('1.Добавить запись сна')
    print('1.Посмотреть историю')
    print('3.Общая сатитистика')
    print('4.Статистика за 7 дней')
    print('0.Выход')
    print('-----------------------')

def add_record():
    date = input('Дата отхода ко сну (ДД.ММ.ГГГГ)').strip()
    sleep = input('Время отхода ко сну (ЧЧ:ММ)').strip()
    wake = input('Время пробуждения (ЧЧ:ММ)').strip()

    sleep_date = datetime.strptime



def main():
    while True:
        show_menu()
        choice = input('Выберите действие: ').strip()
        if choice == '1':
            print('Добавление записи')
        elif choice == '2':
            print('Просмотр истории')
        elif choice == '3':
            print('Общая статистика')
        elif choice == '4':
            print('Статистика  за 7 дней')
        elif choice == '0':
            print('До встречи')
            break
        else:
            print('Нету такого пункта, попробуйте еще раз')
main()