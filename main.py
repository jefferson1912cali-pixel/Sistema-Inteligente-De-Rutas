import heapq
import matplotlib.pyplot as plt
import networkx as nx

# ==============================
# 1. GRAFO AMPLIADO
# ==============================

grafo = {
    "Portal Norte": {"Calle 100": 5, "Suba": 7},
    "Calle 100": {"Portal Norte": 5, "Héroes": 3, "Chapinero": 4},
    "Suba": {"Portal Norte": 7, "Engativá": 4},
    "Héroes": {"Calle 100": 3, "Centro": 6},
    "Chapinero": {"Calle 100": 4, "Centro": 5},
    "Engativá": {"Suba": 4, "Centro": 5, "Aeropuerto": 6},
    "Aeropuerto": {"Engativá": 6, "Centro": 8},
    "Centro": {"Héroes": 6, "Engativá": 5, "Chapinero": 5, "Sur": 7},
    "Sur": {"Centro": 7}
}

# ==============================
# 2. REGLAS
# ==============================

def conexion_directa(origen, destino):
    return destino in grafo.get(origen, {})

def es_ruta_corta(costo):
    return costo < 50  # más flexible ahora

def es_mejor_opcion(costo_actual, nuevo_costo):
    return nuevo_costo < costo_actual

# ==============================
# 3. HEURÍSTICA
# ==============================

heuristica = {
    "Portal Norte": 12,
    "Calle 100": 10,
    "Suba": 11,
    "Héroes": 8,
    "Chapinero": 6,
    "Engativá": 7,
    "Aeropuerto": 9,
    "Centro": 3,
    "Sur": 0
}

# ==============================
# 4. A*
# ==============================

def a_estrella(inicio, fin):
    cola = []
    heapq.heappush(cola, (0, inicio))

    costos = {inicio: 0}
    padres = {inicio: None}

    while cola:
        _, actual = heapq.heappop(cola)

        if actual == fin:
            break

        for vecino, costo in grafo[actual].items():

            if not conexion_directa(actual, vecino):
                continue

            nuevo_costo = costos[actual] + costo

            if not es_ruta_corta(nuevo_costo):
                continue

            if vecino not in costos or es_mejor_opcion(costos.get(vecino, float('inf')), nuevo_costo):

                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]

                heapq.heappush(cola, (prioridad, vecino))
                padres[vecino] = actual

    return reconstruir_ruta(padres, fin), costos.get(fin, float('inf'))

# ==============================
# 5. RECONSTRUIR RUTA
# ==============================

def reconstruir_ruta(padres, fin):
    ruta = []
    nodo = fin

    while nodo is not None:
        ruta.append(nodo)
        nodo = padres.get(nodo)

    return ruta[::-1]

# ==============================
# 6. VISUALIZACIÓN DEL MAPA
# ==============================

def dibujar_mapa(ruta):
    G = nx.Graph()

    for nodo, vecinos in grafo.items():
        for vecino, peso in vecinos.items():
            G.add_edge(nodo, vecino, weight=peso)

    pos = nx.spring_layout(G)

    plt.figure(figsize=(10, 7))

    # Dibujar grafo completo
    nx.draw(G, pos, with_labels=True, node_size=2000, font_size=8)

    # Resaltar ruta
    if len(ruta) > 1:
        edges_ruta = list(zip(ruta, ruta[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges_ruta, width=4)

    plt.title("Mapa del Sistema de Transporte")
    plt.show()

# ==============================
# 7. EJECUCIÓN
# ==============================

def ejecutar_sistema():
    print("===================================")
    print("  SISTEMA INTELIGENTE DE RUTAS")
    print("===================================\n")

    origen = input("Origen: ")
    destino = input("Destino: ")

    if origen not in grafo or destino not in grafo:
        print("Error: estación no válida")
        return

    ruta, costo = a_estrella(origen, destino)

    if costo == float('inf'):
        print("No hay ruta disponible")
        return

    print("\nMejor ruta:")
    print(" → ".join(ruta))
    print("Costo:", costo)

    # Mostrar mapa
    dibujar_mapa(ruta)

if __name__ == "__main__":
    ejecutar_sistema()