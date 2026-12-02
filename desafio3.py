
from mapa import mapa_romenia, heuristica_bucareste


def criar_no_inicial(cidade):
    g = 0
    h = heuristica_bucareste[cidade]
    return (g + h, g, cidade, [cidade])


def expandir_proximo(fronteira):
    no = fronteira.pop(0)
    f_atual, g_atual, cidade_atual, caminho = no

    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        novo_g = g_atual + custo_estrada
        novo_h = heuristica_bucareste[vizinho]
        novo_f = novo_g + novo_h
        novo_caminho = caminho + [vizinho]
        fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

    return cidade_atual


def ordenar_fronteira(fronteira, indice):
    fronteira.sort(key=lambda no: no[indice])


def mostrar_fronteira(fronteira, titulo):
    print()
    print(titulo)
    for item in fronteira:
        print(' ', item)


fronteira = [criar_no_inicial('Arad')]
print('Fronteira no começo:', fronteira)


expandir_proximo(fronteira)
ordenar_fronteira(fronteira, 0)
mostrar_fronteira(fronteira, 'Fronteira ordenada por f depois de expandir Arad:')


expandir_proximo(fronteira)
ordenar_fronteira(fronteira, 0)
mostrar_fronteira(fronteira, 'Fronteira ordenada por f depois de expandir Sibiu:')

# Por que Arad apareceu na fronteira de novo Porque as estradas no mapa são mão dupla (Arad <-> Sibiu) e o algoritmo ainda não guarda uma lista de cidades já visitadas (exploradas) para evitar voltar.

ordenar_fronteira(fronteira, 1)
mostrar_fronteira(fronteira, 'Fronteira ordenada por g (posição 1 da tupla):')

proximo = fronteira.pop(0)
print()
print('Próximo nó a expandir (menor g):', proximo[2], 'com g =', proximo[1])
