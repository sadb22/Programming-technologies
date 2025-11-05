
import streamlit as st                      
from cbr_parser import load_cbr_data  

#Заголовок приложения
st.title("Конвертер валют по данным ЦБ РФ)")

# 1. Загружаем данные с сайта ЦБ
try:
    df = load_cbr_data()                      # Вызываем функцию из другого модуля
    st.success("Курсы валют успешно загружены!")  # Сообщение при успехе
except Exception as e:
    st.error(f"Ошибка при загрузке данных : {e}")  # Если ошибка — показываем её
    st.stop()                                     # Останавливаем выполнение программы

# 2. Показываем таблицу с курсами пользователю
st.dataframe(df)  # Отображаем весь DataFrame прямо в приложении Streamlit

# 3. Создаём выпадающие списки выбора валют
currencies = df["Букв. код"].tolist()   # Получаем список всех валют
from_currency = st.selectbox("Из валюты:", currencies, index=currencies.index("USD")) # Выбор исходной валюты, по умолчанию - доллар
to_currency = st.selectbox("В валюту:", currencies, index=currencies.index("RUB")) # Выбор целевой валюты, по умолчанию — рубль
       
# 4. Поле для ввода суммы
amount = st.number_input("Сумма для конвертации:", min_value=0.0, value=100.0, step=1.0)

# 5. Кнопка конвертации
if st.button("Конвертировать"):

    # Получаем курс выбранных валют с учётом количества единиц
    from_rate = df.loc[df["Букв. код"] == from_currency, "Курс"].values[0] / df.loc[df["Букв. код"] == from_currency, "Единиц"].values[0]
    to_rate = df.loc[df["Букв. код"] == to_currency, "Курс"].values[0] / df.loc[df["Букв. код"] == to_currency, "Единиц"].values[0]

    # Выполняем пересчёт
    result = amount * (from_rate / to_rate)

    # Показываем результат пользователю
    st.success(f"{amount} {from_currency} = {result:.2f} {to_currency}")

