import streamlit as st
from datetime import date

st.title("Cuenta regresiva para tú cumpleaños, Solecito ")
st.write("Algo especial se está preparando… 💙")

hoy = date.today()
cumple = date(hoy.year, 1, 22)

if hoy > cumple:
    cumple = date(hoy.year + 1, 1, 22)

dias_faltantes = (cumple - hoy).days

st.subheader(f"Faltan {dias_faltantes} días 💫")

if dias_faltantes == 0:
    st.success("¡HOY ES TU DÍA! 🎉🎂💙")
else:
    st.info("La espera también es parte del regalo 😉")
