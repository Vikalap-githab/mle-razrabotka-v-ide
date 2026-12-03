import pandas as pd
from src.reporter import DataFrameReporter

def main():
    # 1. Загружаем данные из папки data/
    data = pd.read_csv('data/payments.csv')
    
    # 2. Инициализируем объект класса (с настройками по умолчанию)
    reporter = DataFrameReporter()
    
    # 3. Вызываем метод show_report и передаем данные
    reporter.show_report(data, title="Итоговый отчет по платежам")

if __name__ == '__main__':
    main()