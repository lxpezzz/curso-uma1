import random


def tipo_dado_valido(t):
    return t in [4, 6, 8, 10, 12, 20]


def lanzar_dados(n, t=6):
    if not tipo_dado_valido(t):
        raise ValueError("Tipo de dado no válido")

    lista_dados = []

    for i in range(n):
        dado = random.randint(1, t)
        lista_dados.append(dado)

    return lista_dados


def relanzar_decision(decision, lista_dados, t):
    pass

def encontrar(lista_dados, valor_umbral):
    pass


def relanzar_indices(lista_indices, lista_dados, t):
    pass


def puntuacion(lista_dados):
    pass