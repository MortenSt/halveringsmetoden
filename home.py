import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Sideoppsett
st.set_page_config(page_title="Halveringsmetoden Visualisert", layout="wide")
st.title("🔍 Visualisering av Halveringsmetoden")

# Sidebar for input
st.sidebar.header("Innstillinger")
funksjon_str = st.sidebar.text_input("Definer funksjonen f(x):", "x**3 - x - 2")
a = st.sidebar.number_input("Startverdi a:", value=1.0)
b = st.sidebar.number_input("Sluttverdi b:", value=2.0)
iterasjoner = st.sidebar.slider("Antall iterasjoner:", 1, 15, 5)

# Trygg evaluering av funksjonen
def f(x):
    return eval(funksjon_str)

# Beregning av halveringsmetoden steg for steg
steg_historikk = []
a_temp, b_temp = a, b

if f(a_temp) * f(b_temp) >= 0:
    st.error("Metoden krever at f(a) og f(b) har ulikt fortegn!")
else:
    for i in range(iterasjoner):
        midtpunkt = (a_temp + b_temp) / 2
        steg_historikk.append((a_temp, b_temp, midtpunkt))
        
        if f(a_temp) * f(midtpunkt) < 0:
            b_temp = midtpunkt
        else:
            a_temp = midtpunkt

    # Visualisering
    fig, ax = plt.subplots(figsize=(10, 5))
    x_vals = np.linspace(a - 0.5, b + 0.5, 400)
    y_vals = f(x_vals)
    
    ax.plot(x_vals, y_vals, label=f"f(x) = {funksjon_str}", color="black", lw=1)
    ax.axhline(0, color='black', linewidth=0.5, linestyle='--')
    
    # Tegn det valgte steget
    valgt_steg = iterasjoner - 1
    a_n, b_n, m_n = steg_historikk[valgt_steg]
    
    ax.axvline(a_n, color='red', linestyle='--', label=f'a = {a_n:.4f}')
    ax.axvline(b_n, color='blue', linestyle='--', label=f'b = {b_n:.4f}')
    ax.plot(m_n, f(m_n), 'go', label=f'Midtpunkt = {m_n:.4f}')
    
    ax.fill_between([a_n, b_n], -10, 10, color='yellow', alpha=0.2, label="Aktivt intervall")
    
    ax.set_ylim(min(y_vals), max(y_vals))
    ax.legend()
    st.pyplot(fig)

    # Informasjon om resultatet
    st.write(f"### Resultat etter {iterasjoner} iterasjoner:")
    st.success(f"Estimert nullpunkt er ca. **{m_n:.6f}**")
