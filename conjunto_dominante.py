from itertools import combinations
from math import comb
from random import Random
from time import perf_counter


def encontrar_conjunto_dominante(grafo, limite):
    """Devuelve un conjunto dominante de tamaño no superior a `limite`.

    El grafo se representa mediante un diccionario: cada clave es un vértice
    y su valor es el conjunto de vértices adyacentes a él. El grafo debe ser
    no dirigido y sus adyacencias deben ser coherentes.
    """
    if limite < 0:
        raise ValueError("El límite no puede ser negativo.")

    vertices = list(grafo)

    # Se prueban primero los conjuntos más pequeños para devolver una solución
    # mínima, siempre que su tamaño no supere el límite indicado.
    for tamano in range(min(limite, len(vertices)) + 1):
        for seleccion in combinations(vertices, tamano):
            dominados = set(seleccion)

            # Un vértice está dominado si se ha seleccionado o es vecino de uno
            # de los vértices seleccionados.
            for vertice in seleccion:
                dominados.update(grafo[vertice])

            if len(dominados) == len(vertices):
                return set(seleccion)

    return None


def generar_grafo_aleatorio(numero_vertices, numero_aristas, semilla=None):
    """Genera un grafo no dirigido con los tamaños solicitados.

    La semilla es opcional: si se proporciona, se puede reproducir el mismo
    grafo en ejecuciones posteriores.
    """
    if numero_vertices < 0:
        raise ValueError("El número de vértices no puede ser negativo.")

    maximo_aristas = numero_vertices * (numero_vertices - 1) // 2
    if not 0 <= numero_aristas <= maximo_aristas:
        raise ValueError(
            f"El número de aristas debe estar entre 0 y {maximo_aristas}."
        )

    grafo = {vertice: set() for vertice in range(1, numero_vertices + 1)}
    aristas_posibles = list(combinations(grafo, 2))
    aristas_elegidas = Random(semilla).sample(aristas_posibles, numero_aristas)

    # Cada arista se guarda en ambos sentidos porque el grafo no es dirigido.
    for primero, segundo in aristas_elegidas:
        grafo[primero].add(segundo)
        grafo[segundo].add(primero)

    return grafo


def medir_complejidad(grafo, limite):
    """Mide el tiempo observado y calcula el máximo de combinaciones posibles.

    El número decombinaciones es una medida del espacio de búsqueda, no un tiempo exacto.
    """
    if limite < 0:
        raise ValueError("El límite no puede ser negativo.")

    numero_vertices = len(grafo)
    maximo = min(limite, numero_vertices)
    combinaciones_maximas = sum(
        comb(numero_vertices, tamano) for tamano in range(maximo + 1)
    )

    inicio = perf_counter()
    solucion = encontrar_conjunto_dominante(grafo, limite)
    tiempo = perf_counter() - inicio

    return {
        "tiempo_segundos": tiempo,
        "combinaciones_maximas": combinaciones_maximas,
        "solucion": solucion,
    }


if __name__ == "__main__":
    try:
        numero_vertices = int(input("Número de vértices: "))
        numero_aristas = int(input("Número de aristas: "))
        grafo = generar_grafo_aleatorio(numero_vertices, numero_aristas)
        limite = int(input("Tamaño máximo del conjunto dominante: "))

        if limite < 0:
            raise ValueError("El límite no puede ser negativo.")

        # Se muestra la instancia concreta antes de resolverla.
        print("\nGrafo aleatorio creado:")
        for vertice, vecinos in grafo.items():
            print(f"  {vertice}: {sorted(vecinos)}")

        resultado = medir_complejidad(grafo, limite)
        print(f"\nTiempo observado: {resultado['tiempo_segundos']:.6f} segundos")
        print(
            "Combinaciones que podría examinar como máximo: "
            f"{resultado['combinaciones_maximas']}"
        )
        if resultado["solucion"] is None:
            print("No existe solución dentro del límite indicado.")
        else:
            print(f"Conjunto dominante encontrado: {sorted(resultado['solucion'])}")
    except ValueError as error:
        print(f"Entrada no válida: {error}")
