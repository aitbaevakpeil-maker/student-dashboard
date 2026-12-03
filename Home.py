
import hmac
import streamlit as st

# Настройки страницы
st.set_page_config(
    page_title="Дашборд студента",
    page_icon="🎓",
    layout="wide"
)


# Состояние авторизации
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False


# Страница входа
def login():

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


# Выход из приложения
def logout():

    st.session_state["authenticated"] = False

    st.rerun()


# Навигация после входа
if st.session_state["authenticated"]:

    with st.sidebar:
        st.button("Выйти", on_click=logout)

    pages = {
        "Главная": [
            st.Page(
                "pages/0_Dashboard.py",
                title="Дашборд",
                icon="🏠",
                default=True
            )
        ],

        "Планирование": [
            st.Page(
                "pages/1_Weather.py",
                title="Погода",
                icon="🌤️"
            ),

            st.Page(
                "pages/2_Notes.py",
                title="Учебные заметки",
                icon="📝"
            )
        ],

        "Учёба": [
            st.Page(
                "pages/3_Model.py",
                title="Анализ успеваемости",
                icon="📊"
            )
        ]
    }

    pg = st.navigation(pages)

else:

    # Без пароля доступна только страница входа
    pg = st.navigation([
        st.Page(
            login,
            title="Вход",
            icon="🔐",
            default=True
        )
    ])


# Запуск выбранной страницы
pg.run()
