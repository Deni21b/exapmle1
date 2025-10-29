import streamlit as st
import numpy as np
from scipy import stats
import pandas as pd

st.title(" Статистически показатели в Python")

# Данни
data1 = [4, 1, 7]
data2 = [4, 2, 4, 3, 2, 2]

st.header(" Данни")
st.write("Първи набор от данни:", data1)
st.write("Втори набор от данни:", data2)

# Средна стойност
mean_val = np.mean(data1)

# Медиана
median_val = np.median(data1)

# Мода
mode_val = stats.mode(data2, keepdims=True).mode[0]

# Таблица с резултати
results = {
    "Показател": ["Средна стойност", "Медиана", "Мода"],
    "Резултат": [mean_val, median_val, mode_val]
}

df = pd.DataFrame(results)

st.header("2️⃣ Резултати в таблица")
st.table(df)

# Визуализация на данните
st.header("3️⃣ Графична визуализация")
st.bar_chart(data1, use_container_width=True)

st.success(" Готово! Тази програма показва как се изчисляват основните статистически показатели.")
