import streamlit as st

# ⚪ Streamlit aplikace - jednoduchá verze
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# 🌐 Titulek aplikace
st.title("⚪ Body na kružnici")
st.write("Vyber počet bodů, poloměr a barvu. Aplikace vygeneruje body na kružnici.")

# 📥 VSTUPY UŽIVATELE
num_points = st.slider("Počet bodů", 3, 500, 10)
radius = st.number_input("Poloměr kružnice", value=10.0, step=1.0)
color = st.color_picker("Barva bodů", "#FF0000")

# 🔄 GENEROVÁNÍ BODŮ NA KRUŽNICI
angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
x_coords = radius * np.cos(angles)
y_coords = radius * np.sin(angles)

# 📊 VYKRESLENÍ GRAFU
fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(x_coords, y_coords, 'o', color=color, markersize=8, label='Body na kružnici')

# obrysová kružnice
circle = plt.Circle((0, 0), radius, color='gray', fill=False, linestyle='--', label='Kružnice')
ax.add_patch(circle)

ax.set_aspect('equal', adjustable='box')
ax.set_title(f'{num_points} bodů na kružnici (poloměr {radius})')
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.grid(True)
ax.legend()
st.pyplot(fig)

# 📌 VÝPIS SOUŘADNIC
st.subheader("📍 Souřadnice bodů (X, Y):")
for i in range(num_points):
    st.write(f"Bod {i+1}: ({x_coords[i]:.2f}, {y_coords[i]:.2f})")
