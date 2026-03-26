import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
import folium

from main import a_estrella, grafo

# ==============================
# 1. COORDENADAS (tipo Google Maps)
# ==============================

coordenadas = {
    "Portal Norte": (4.7500, -74.0500),
    "Calle 100": (4.6800, -74.0500),
    "Suba": (4.7600, -74.0800),
    "Héroes": (4.6700, -74.0600),
    "Chapinero": (4.6500, -74.0600),
    "Engativá": (4.7000, -74.1000),
    "Aeropuerto": (4.7000, -74.1400),
    "Centro": (4.6100, -74.0700),
    "Sur": (4.5500, -74.0900)
}

# ==============================
# 2. MAPA TIPO GOOGLE MAPS
# ==============================

def generar_mapa(ruta):
    mapa = folium.Map(location=[4.65, -74.08], zoom_start=12)

    # Agregar marcadores
    for punto in ruta:
        folium.Marker(
            location=coordenadas[punto],
            popup=punto
        ).add_to(mapa)

    # Dibujar línea de ruta
    puntos_ruta = [coordenadas[p] for p in ruta]
    folium.PolyLine(puntos_ruta).add_to(mapa)

    mapa.save("ruta.html")
    webbrowser.open("ruta.html")

# ==============================
# 3. FUNCIÓN PRINCIPAL
# ==============================

def calcular_ruta():
    origen = combo_origen.get()
    destino = combo_destino.get()

    if origen == "" or destino == "":
        messagebox.showerror("Error", "Seleccione origen y destino")
        return

    ruta, costo = a_estrella(origen, destino)

    if costo == float('inf'):
        messagebox.showwarning("Sin ruta", "No se encontró ruta disponible")
        return

    resultado.set(f"Ruta: {' → '.join(ruta)}\nCosto: {costo}")

    # Mostrar mapa
    generar_mapa(ruta)

# ==============================
# 4. INTERFAZ GRÁFICA
# ==============================

ventana = tk.Tk()
ventana.title("Sistema Inteligente de Rutas IA")
ventana.geometry("500x400")

titulo = tk.Label(ventana, text="Sistema de Rutas (IA)", font=("Arial", 16))
titulo.pack(pady=10)

# Origen
tk.Label(ventana, text="Origen:").pack()
combo_origen = ttk.Combobox(ventana, values=list(grafo.keys()))
combo_origen.pack()

# Destino
tk.Label(ventana, text="Destino:").pack()
combo_destino = ttk.Combobox(ventana, values=list(grafo.keys()))
combo_destino.pack()

# Botón
btn = tk.Button(ventana, text="Calcular Ruta", command=calcular_ruta)
btn.pack(pady=20)

# Resultado
resultado = tk.StringVar()
label_resultado = tk.Label(ventana, textvariable=resultado)
label_resultado.pack()

ventana.mainloop()