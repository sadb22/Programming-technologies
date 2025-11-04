import streamlit as st
import pandas as pd
from cbr_parser import load_cbr_data

st.set_page_config(page_title="Конвертер валют ЦБ РФ", page_icon="💰")

st.title("💰 Конвертер валют по курсу ЦБ РФ")

# Загружаем курсы валют
try:
    df = load_cbr_data()
    st.success("Данные успешно загружены!")
except Exception as e:
    st.error(f"Ошибка при загрузке данных: {e}")
    st.stop()

# Выбор валют
currencies = df["Букв. код"].tolist()
from_currency = st.selectbox("Из валюты:", currencies, index=currencies.index("USD") if "USD" in currencies else 0)
to_currency = st.selectbox("В валюту:", currencies, index=currencies.index("RUB") if "RUB" in currencies else 0)

amount = st.number_input("Введите сумму:", min_value=0.0, value=100.0, step=1.0)

# Конвертация
try:
    from_rate = df.loc[df["Букв. код"] == from_currency, "Курс"].values[0] / df.loc[df["Букв. код"] == from_currency, "Единиц"].values[0]
    to_rate = df.loc[df["Букв. код"] == to_currency, "Курс"].values[0] / df.loc[df["Букв. код"] == to_currency, "Единиц"].values[0]

    result = amount * from_rate / to_rate
    st.write(f"**Результат:** {amount:.2f} {from_currency} = {result:.2f} {to_currency}")
except Exception as e:
    st.error(f"Ошибка при конвертации: {e}")

# Кнопка для просмотра таблицы
if st.checkbox("Показать таблицу курсов"):
    st.dataframe(df)
