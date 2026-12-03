
from pathlib import Path

import pandas as pd
import streamlit as st

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


# Проверка авторизации
if not st.session_state.get("authenticated", False):
    st.warning("Сначала войдите на главной странице.")
    st.stop()

st.title("Анализ успеваемости студентов")

st.write(
    "Анализ учебных показателей и прогнозирование "
    "результата обучения с помощью машинного обучения."
)


# 1. Загрузка данных
DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data" / "students.csv"
)

if not DATA_PATH.exists():
    st.error("Файл students.csv не найден в папке data!")
    st.stop()

df = pd.read_csv(DATA_PATH)

features = ["hours", "attendance", "homework"]

required_columns = features + ["result"]

if not all(col in df.columns for col in required_columns):
    st.error("В CSV отсутствуют необходимые столбцы!")
    st.stop()


# 2. Обучение модели
@st.cache_resource
def train_model(data):

    X = data[["hours", "attendance", "homework"]]
    y = data["result"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    return model, accuracy


model, accuracy = train_model(df)


# 3. Основные показатели
st.subheader("Основные показатели")

c1, c2, c3 = st.columns(3)

c1.metric("Количество студентов", len(df))
c2.metric("Признаков", 3)
c3.metric("Accuracy", f"{accuracy:.3f}")


# 4. Таблица данных
st.subheader("Данные студентов")

st.dataframe(
    df,
    hide_index=True
)


# 5. Анализ результатов
st.subheader("Распределение результатов")

result_counts = (
    df.groupby("result")
    .size()
    .reset_index(name="Количество")
)

st.bar_chart(
    result_counts,
    x="result",
    y="Количество"
)

st.write(
    "0 — требуется дополнительная подготовка"
)

st.write(
    "1 — успешный результат"
)


# 6. Предсказание
st.subheader("Прогнозирование результата студента")

st.write("Введите учебные показатели:")

col1, col2, col3 = st.columns(3)

with col1:
    hours = st.slider(
        "Часы обучения",
        1, 10, 5
    )

with col2:
    attendance = st.slider(
        "Посещаемость (%)",
        0, 100, 75
    )

with col3:
    homework = st.slider(
        "Домашние задания (%)",
        0, 100, 75
    )


# 7. Получение предсказания
if st.button("Предсказать результат"):

    new_student = pd.DataFrame({
        "hours": [hours],
        "attendance": [attendance],
        "homework": [homework]
    })

    prediction = model.predict(new_student)[0]

    probabilities = model.predict_proba(new_student)[0]

    if prediction == 1:

        st.success(
            "Прогноз модели: успешный результат обучения"
        )

    else:

        st.warning(
            "Прогноз модели: требуется дополнительная подготовка"
        )

    st.subheader("Вероятности результатов")

    probability_df = pd.DataFrame({
        "Результат": [
            "Требуется подготовка",
            "Успешный результат"
        ],
        "Вероятность": probabilities
    })

    st.bar_chart(
        probability_df,
        x="Результат",
        y="Вероятность"
    )

st.caption(
    "Модель обучена на небольшом учебном наборе данных. "
    "Её прогнозы используются только для демонстрации."
)
