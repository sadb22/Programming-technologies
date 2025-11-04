import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import date

def load_cbr_data():
    """Загружает таблицу курсов валют с сайта ЦБ и сохраняет её в CSV."""
    url = "https://www.cbr.ru/currency_base/daily/"
    response = requests.get(url)
    response.encoding = "utf-8"

    if response.status_code != 200:
        raise Exception(f"Ошибка при загрузке страницы: {response.status_code}")

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", class_="data")

    # Извлекаем заголовки таблицы (их сейчас 6)
    headers = [th.text.strip() for th in table.find_all("th")]

    # Извлекаем все строки
    rows = []
    for tr in table.find_all("tr")[1:]:
        cells = [td.text.strip() for td in tr.find_all("td")]
        if cells:
            rows.append(cells)

    df = pd.DataFrame(rows, columns=headers)

    # Добавляем рубль вручную (его нет в таблице)
    rub_row = pd.DataFrame([["643", "RUB", "1", "Российский рубль", "1,0000"]],
                           columns=headers)
    df = pd.concat([df, rub_row], ignore_index=True)

    # Преобразуем числовые поля
    df["Единиц"] = df["Единиц"].astype(int)
    df["Курс"] = df["Курс"].str.replace(",", ".").astype(float)

    # Сохраняем в CSV
    filename = f"currency_rates_{date.today()}.csv"
    df.to_csv(filename, index=False, encoding="utf-8-sig")

    print(f"✅ Данные успешно сохранены в файл {filename}")
    return df
