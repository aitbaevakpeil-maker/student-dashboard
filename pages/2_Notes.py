
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st

# Проверка авторизации
if not st.session_state.get("authenticated", False):
    st.warning("Сначала войдите на главной странице.")
    st.stop()


# Путь к базе данных
DB_PATH = Path("data/notes.db")
DB_PATH.parent.mkdir(exist_ok=True)


# Подключение к базе данных
def get_conn():
    return sqlite3.connect(DB_PATH)


# Создание таблицы
def init_db():
    with closing(get_conn()) as conn, conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                body TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )


# Добавление заметки
def add_note(title, body):
    with closing(get_conn()) as conn, conn:
        conn.execute(
            "INSERT INTO notes (title, body) VALUES (?, ?)",
            (title, body)
        )



# Получение всех заметок
def load_notes():
    with closing(get_conn()) as conn:
        return conn.execute(
            "SELECT id, title, body, "
            "datetime(created_at, '+6 hours') "
            "FROM notes ORDER BY id DESC"
        ).fetchall()



# Удаление заметки
def delete_note(note_id):
    with closing(get_conn()) as conn, conn:
        conn.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,)
        )


# Инициализация базы данных
init_db()


st.title("Учебные заметки")

st.write(
    "Здесь можно сохранять конспекты, "
    "задания и другую информацию по учёбе."
)


# Форма добавления заметки
with st.form("note_form", clear_on_submit=True):


    title = st.text_input("Название предмета или задания")

    body = st.text_area("Описание или конспект")


    submitted = st.form_submit_button("Сохранить")


# Проверка и сохранение
if submitted:

    if title.strip():

        add_note(title.strip(), body)

        st.success("Заметка сохранена")

    else:

        st.error("Заголовок не может быть пустым")


# Просмотр заметок

st.subheader("Мои учебные заметки")


for note_id, note_title, note_body, created in load_notes():

    with st.expander(f"{note_title} — {created}"):

        st.write(note_body)

        st.button(
            "Удалить",
            key=f"del_{note_id}",
            on_click=delete_note,
            args=(note_id,)
        )
