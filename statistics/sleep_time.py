import statistics
def sleep_time():
    print("----------------------")
    print("---Сколько вы спите---")
    print("----------------------")
    times = [7.10, 7.31, 5.8, 10.24, 10.56, 7.1, 7.4, 6.30, 7.33, 8.7]
    sleep = statistics.mean(times)
    print(f"Среднее время сна: {sleep} часов")
    if 7 <= sleep >= 9:
        print("Вам хватает сна")
    else:
        print("Сна недостаточно")
        statistics.variance(times)
        print(f"дисперсия сна: {sleep}")
sleep_time()