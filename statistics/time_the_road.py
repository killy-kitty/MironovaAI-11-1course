import statistics
def time_analysis():
    print("---------------------------------------------")
    print("-----За сколько ты доезжаешь до колледжа-----")
    print("---------------------------------------------")
    times = []
    for i in range(10):
        time = int(input(f"День {i + 1}: "))
        times.append(time)
    mean_time = statistics.mean(times)
    median_time = statistics.median(times)
    print(f"Среднее время в дороге: {mean_time} минут")
    print(f"Медиана времени в дороге: {median_time} минут")
time_analysis()
