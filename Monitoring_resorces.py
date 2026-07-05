import psutil 
import time   
from datetime import datetime


def monitor_resources(interval, duration):
    try:
        test = psutil.cpu_percent()
    except Exception as e:
        print("ОШИБКА: Библиотека psutil не установлена или не работает!")
        return  
    
    end_time = time.time() + duration
    
    print("=" * 50)
    print(" МОНИТОРИНГ СИСТЕМЫ ЗАПУЩЕН")
    print(f" Интервал: {interval} сек | Длительность: {duration} сек")
    print("=" * 50)
    
    counter = 1
   
    while time.time() < end_time:
        start_cycle = time.time()  # Запоминаем время начала цикла
        now = datetime.now().strftime("%H:%M:%S")

        cpu = psutil.cpu_percent(interval=0.5) 
        memory = psutil.virtual_memory().percent 
        disk = psutil.disk_usage('/').percent   
        
        print(f"[{now}] #{counter:2} | "
              f" CPU: {cpu:>3}% | "
              f" RAM: {memory:>3}% | "
              f" Disk: {disk:>3}%")
        counter += 1
        
        elapsed = time.time() - start_cycle
        time.sleep(max(0, interval - elapsed))
    
    print("=" * 50)
    print(" МОНИТОРИНГ ЗАВЕРШЁН")
    print(f" Общее количество измерений: {counter - 1}")
    print("=" * 50)

if __name__ == "__main__":
    monitor_resources(interval=2, duration=8)