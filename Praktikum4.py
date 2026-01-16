import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Pie Chart Keilmuan SKP")

#1. Membaca fi;e sxcel
df=pd.read_excel("data_skp_2.xlsx")

#2. Group berdasarkan keilmuan
grouped = df.groupby("keilmuan")["JUDUL"].count().reset_index()

labels = grouped["keilmuan"]
values = grouped["JUDUL"]

#3.plot pie chart
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
ax.set_title("Proporsi Judul Penelitian Berdasarkan Keilmuana")

#4. Tampilkan ke streamlit
st.pyplot(fig)

# Tampilkan tabel data juga
st.subheader("Tabel Dataa Per Keilmuan")
st.dataframe(grouped)