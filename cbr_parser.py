
import requests                  
import pandas as pd              
from bs4 import BeautifulSoup    
from datetime import date        

def load_cbr_data():
    # 1. Загружаем страницу с курсами валют
    url = "https://www.cbr.ru/currency_base/daily/"
    response = requests.get(url)

    #  2. Парсим HTML и находим таблицу
    soup = BeautifulSoup(response.text, "html.parser")  # Разбираем HTML
    table = soup.find("table", class_="data")           # Ищем таблицу по классу "data"

    #  3. Извлекаем заголовки таблицы (названия столбцов)
    headers = [th.text.strip() for th in table.find_all("th")]

    #  4. Извлекаем строки с данными
    rows = []
    for tr in table.find_all("tr")[1:]:                 
        cells = [td.text.strip() for td in tr.find_all("td")]  # Достаём текст ячеек
        if cells:                                       # Если строка не пустая
            rows.append(cells)                          # Добавляем её в список строк

    # 5. Создаём DataFrame из строк и заголовков
    df = pd.DataFrame(rows, columns=headers)

    # 6. Добавляем рубль вручную (его нет в таблице ЦБ)
    # Формат строки: [Цифровой код, Буквенный код, Единиц, Валюта, Курс]
    rub_row = pd.DataFrame([["643", "RUB", "1", "Российский рубль", "1,0000"]], columns=headers)
    df = pd.concat([df, rub_row], ignore_index=True)    # Добавляем строку рубля в таблицу

    #7. Преобразуем нужные столбцы к числам
    df["Единиц"] = df["Единиц"].astype(int)             
    df["Курс"] = df["Курс"].str.replace(",", ".").astype(float)  

    #8. Сохраняем итоговую таблицу в CSV-файл
    filename = f"currency_rates_{date.today()}.csv"      
    df.to_csv(filename, index=False, encoding="utf-8-sig")  

    #9. Выводим подтверждение и возвращаем DataFrame
    print(f"--- Данные успешно сохранены в файл ---{filename}")
    return df  
