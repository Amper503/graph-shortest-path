import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import time

# Función para generar una matriz simétrica aleatoria
def generar_matriz(n):
    matriz = np.random.randint(1, 10, size=(n, n))
    matriz_simetrica = (matriz + matriz.T) // 2
    np.fill_diagonal(matriz_simetrica, 0)
    return matriz_simetrica

# Función para mostrar el grafo con el camino mínimo paso a paso
def mostrar_proceso_dijkstra(G, nodo_inicio, nodo_fin):
    # Inicializar distancias y predecesores
    distancias = {nodo: float('inf') for nodo in G.nodes()}
    distancias[nodo_inicio] = 0
    predecesores = {nodo: None for nodo in G.nodes()}
    
    visitados = set()
    
    # Visualización inicial del grafo
    pos = nx.spring_layout(G)
    labels = nx.get_edge_attributes(G, 'weight')
    
    fig, ax = plt.subplots()

    while visitados != set(G.nodes()):
        # Seleccionar el nodo con la distancia más pequeña que no ha sido visitado
        nodo_actual = min((nodo for nodo in distancias if nodo not in visitados), key=lambda nodo: distancias[nodo])

        visitados.add(nodo_actual)

        # Dibujar el grafo con los nodos ya visitados resaltados
        colores_nodos = ['red' if nodo in visitados else 'skyblue' for nodo in G.nodes()]
        nx.draw(G, pos, with_labels=True, node_color=colores_nodos, node_size=700, font_size=10, ax=ax)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, ax=ax)
        
        plt.pause(1)  # Pausa para visualizar cada paso

        # Relajación de los vecinos
        for vecino in G.neighbors(nodo_actual):
            if vecino not in visitados:
                nueva_distancia = distancias[nodo_actual] + G[nodo_actual][vecino]['weight']
                if nueva_distancia < distancias[vecino]:
                    distancias[vecino] = nueva_distancia
                    predecesores[vecino] = nodo_actual

        # Limpiar para actualizar en la siguiente iteración
        ax.clear()

    # Reconstruir el camino mínimo
    camino_minimo = []
    nodo = nodo_fin
    while nodo is not None:
        camino_minimo.insert(0, nodo)
        nodo = predecesores[nodo]

    # Mostrar el camino mínimo encontrado en rojo
    print(f"Camino mínimo entre {nodo_inicio} y {nodo_fin}: {camino_minimo} con una distancia de {distancias[nodo_fin]}")
    
    # Resaltar el camino mínimo en la gráfica
    colores_nodos = ['red' if nodo in camino_minimo else 'skyblue' for nodo in G.nodes()]
    nx.draw(G, pos, with_labels=True, node_color=colores_nodos, node_size=700, font_size=10, ax=ax)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, ax=ax)
    
    # Dibujar el camino mínimo resaltando las aristas
    camino_aristas = [(camino_minimo[i], camino_minimo[i+1]) for i in range(len(camino_minimo)-1)]
    nx.draw_networkx_edges(G, pos, edgelist=camino_aristas, edge_color='red', width=2, ax=ax)
    
    plt.show()

# Función para construir el grafo y llamar a la función de visualización
def mostrar_grafo_y_camino_minimo(matriz, nodo_inicio, nodo_fin):
    G = nx.Graph()

    # Añadir nodos y aristas al grafo
    n = len(matriz)
    for i in range(n):
        for j in range(i+1, n):
            if matriz[i][j] > 0:
                G.add_edge(i, j, weight=matriz[i][j])

    # Mostrar el proceso de cálculo del camino mínimo paso a paso
    mostrar_proceso_dijkstra(G, nodo_inicio, nodo_fin)



# Función principal
def main():
    n = int(input("Ingrese el valor de n (entre 8 y 16): "))
    if n < 8 or n > 16:
        print("Valor no válido. Debe estar entre 8 y 16.")
        return

    decision = input("¿Desea generar la matriz automáticamente? (si/no): ")
    if decision.lower() == "si":
        matriz = generar_matriz(n)
    else:
        matriz = []
        print("Ingrese los elementos de la matriz (filas separadas por espacios):")
        for i in range(n):
            fila = list(map(int, input().split()))
            matriz.append(fila)
        matriz = np.array(matriz)
    print("Matriz simétrica generada:")
    print(matriz)
         

    nodo_inicio = int(input(f"Ingrese el nodo de inicio (entre 0 y {n-1}): "))
    nodo_fin = int(input(f"Ingrese el nodo de fin (entre 0 y {n-1}): "))

    mostrar_grafo_y_camino_minimo(matriz, nodo_inicio, nodo_fin)

if __name__ == "__main__":
    main()