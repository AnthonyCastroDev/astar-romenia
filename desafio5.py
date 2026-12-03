from mapa import mapa_romenia, heuristica_bucareste


def busca_gulosa(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        #ordena apenas pela heurística h
        fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho in explorados:
                continue
            novo_g = g_atual + custo_estrada
            novo_f = novo_g + heuristica_bucareste[vizinho]
            fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, -1


def a_estrela_teste_antecipado(inicio, objetivo):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho in explorados:
                continue
            novo_g = g_atual + custo_estrada
        
            if vizinho == objetivo:
                return caminho + [vizinho], novo_g

            novo_f = novo_g + heuristica_bucareste[vizinho]
            fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, -1


caminho1, custo1 = busca_gulosa('Arad', 'Bucharest')
print(f'Desafio 1 (Busca Gulosa): {custo1} km -> {" -> ".join(caminho1)}')

caminho2, custo2 = a_estrela_teste_antecipado('Arad', 'Bucharest')
print(f'Desafio 2 (Teste Antecipado): {custo2} km -> {" -> ".join(caminho2)}')
