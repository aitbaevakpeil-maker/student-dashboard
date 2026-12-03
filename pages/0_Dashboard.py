
import streamlit as st

# Проверка авторизации
if not st.session_state.get("authenticated", False):
    st.warning("Сначала войдите в приложение.")
    st.stop()

# Главная страница
st.title("Персональный дашборд студента")

st.write(
    "Приложение для организации учебной "
    "деятельности и анализа данных."
)

st.divider()

st.header("Возможности приложения")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Погода")
    st.write(
        "Просмотр прогноза погоды через API Open-Meteo."
    )

with col2:
    st.subheader("Учебные заметки")
    st.write(
        "Сохранение, просмотр и удаление заметок в SQLite."
    )

with col3:
    st.subheader("Анализ успеваемости")
    st.write(
        "Прогнозирование учебных результатов "
        "с помощью машинного обучения."
    )

st.divider()

st.info("Выберите нужный раздел в боковом меню.")
