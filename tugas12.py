import streamlit as st
import pandas as pd

st.title("Dashboard Keuangan Bisnis")
file = st.sidebar.file_uploader("Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    group = st.sidebar.selectbox("Group", df["Group"].dropna().unique())
    data = df[df["Group"] == group]

    kol1, kol2 = st.columns(2)
    kol1.metric("Jumlah data", len(data))
    rata = round(data["Data_value"].mean(), 1)
    kol2.metric("Rata-rata nilai", rata)

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    tab1.dataframe(data)
    tab2.bar_chart(data, x="Series_title_2", y="Data_value")
else:
    st.info("Unggah CSV: Group, Series_title_2, Data_value")