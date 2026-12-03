
import psycopg
import streamlit as st


# Проверка авторизации
if not st.session_state.get("authenticated", False):
    st.warning("Сначала войдите в приложение.")
    st.stop()


# Подключение к PostgreSQL
def get_conn():
    return psycopg.connect(
        st.secrets["DATABASE_URL"],
        connect_timeout=10
    )


# Создание таблицы заметок
def init_db():
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id BIGSERIAL PRIMARY KEY,
                title TEXT NOT NULL,
                body TEXT,
                created_at TIMESTAMPTZ DEFAULT NOW()
            )
            """
        )


# Добавление заметки
def add_note(title, body):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO notes (title, body) VALUES (%s, %s)",
            (title, body)
        )


# Получение заметок
def load_notes():
    with get_conn() as conn:
        return conn.execute(
            """
            SELECT
                id,
                title,
                body,
                to_char(
                    created_at AT TIME ZONE 'Asia/Bishkek',
                    'YYYY-MM-DD HH24:MI:SS'
                )
            FROM notes
            ORDER BY id DESC
            """
        ).fetchall()


# Удаление заметки
def delete_note(note_id):
    with get_conn() as conn:
        conn.execute(
            "DELETE FROM notes WHERE id = %s",
            (note_id,)
        )


# Проверка подключения и создание таблицы
try:
    init_db()

except Exception:
    st.error(
        "Не удалось подключиться к PostgreSQL. "
        "Проверьте DATABASE_URL и подключение к интернету."
    )
    st.stop()


# Заголовок страницы
st.title("Учебные заметки")

st.write(
    "Здесь можно сохранять конспекты, "
    "задания и другую информацию по учёбе."
)

st.caption("Хранилище данных: PostgreSQL (Neon)")


# Форма добавления заметки
with st.form("note_form", clear_on_submit=True):

    title = st.text_input(
        "Название предмета или задания"
    )

    body = st.text_area(
        "Описание или конспект"
    )

    submitted = st.form_submit_button("Сохранить")


# Сохранение заметки
if submitted:

    if title.strip():

        try:
            add_note(title.strip(), body)
            st.success("Заметка сохранена в PostgreSQL!")

        except psycopg.Error:
            st.error("Ошибка сохранения заметки.")

    else:
        st.error("Заголовок не может быть пустым.")


# Просмотр заметок
st.subheader("Мои учебные заметки")

try:
    notes = load_notes()

except psycopg.Error:
    st.error("Не удалось загрузить заметки.")
    st.stop()


if not notes:
    st.info("Заметок пока нет.")


for note_id, note_title, note_body, created in notes:

    with st.expander(f"{note_title} — {created}"):

        st.write(note_body)

        if st.button(
            "Удалить",
            key=f"del_{note_id}"
        ):

            try:
                delete_note(note_id)
                st.rerun()

            except psycopg.Error:
                st.error("Ошибка удаления заметки.")
