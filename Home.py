import hmac
import streamlit as st


# Настройки страницы
st.set_page_config(
    page_title="Дашборд студента",
    page_icon="🎓",
    layout="wide"
)

# Проверка авторизации
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False


# Форма входа
if not st.session_state["authenticated"]:

    st.title("Вход в приложение")

    st.write("Введите пароль для продолжения.")

    with st.form("login_form"):

        password = st.text_input(
            "Пароль",
            type="password"
        )

        submitted = st.form_submit_button("Войти")

    if submitted:

        if hmac.compare_digest(
            password,
            st.secrets["APP_PASSWORD"]
        ):

            st.session_state["authenticated"] = True

            st.rerun()

        else:

            st.error("Неверный пароль!")

    st.stop()


# Выход из аккаунта
if st.sidebar.button("Выйти"):
    st.session_state["authenticated"] = False
    st.rerun()

# Заголовок приложения
st.title("Персональный дашборд студента")

st.write(
    "Веб-приложение для организации учебной "
    "деятельности, хранения заметок и анализа данных."
)

st.divider()

# Описание проекта
st.header("Возможности приложения")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Погода")
    st.write(
        "Просмотр прогноза погоды через API Open-Meteo "
        "для планирования учебного дня."
    )

with col2:
    st.subheader("Учебные заметки")
    st.write(
        "Добавление, просмотр и удаление заметок "
        "с сохранением в базе данных SQLite."
    )

with col3:
    st.subheader("Анализ успеваемости")
    st.write(
        "Анализ учебных показателей и прогнозирование "
        "результатов обучения с помощью машинного обучения."
    )

st.divider()

st.info(
    "Выберите нужный раздел в боковом меню слева."
)
