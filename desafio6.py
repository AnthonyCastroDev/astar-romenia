from mapa import mapa_romenia, heuristica_bucareste


# Função que faz a busca A* e conta quantas vezes o laço se repete
def busca_a_estrela(inicio, objetivo, heuristica):
    # A fronteira guarda: (custo_total_f, distancia_percorrida_g, cidade_atual, caminho_feito)
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    
    # Conjunto para guardar as cidades que já foram visitadas
    explorados = set()
    
    # Variável para contar quantas voltas o laço while dá
    iteracoes = 0
    # Continua procurando enquanto existirem cidades na fila
    while fronteira:
        # Soma 1 cada vez que o laço começa uma nova rodada
        iteracoes = iteracoes + 1

        # Organiza a fila deixando a cidade com o menor valor de f no começo
        fronteira.sort(key=lambda no: no[0])

        # Tira a primeira cidade da fila para analisar
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Se a cidade que saiu da fila já é o destino, termina e devolve os resultados
        if cidade_atual == objetivo:
            return caminho, g_atual, iteracoes

        # Se a cidade já foi analisada antes, pula para a próxima
        if cidade_atual in explorados:
            continue

        # Marca a cidade atual como já visitada
        explorados.add(cidade_atual)

        # Olha todas as cidades vizinhas ligadas à cidade atual
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            # Só coloca na fila se o vizinho ainda não foi visitado
            if vizinho not in explorados:
                # Soma a distância já percorrida com a distância da estrada até o vizinho
                novo_g = g_atual + custo_estrada
                
                # Soma a distância real (g) com a estimativa até o destino (h)
                novo_f = novo_g + heuristica[vizinho]
                
                # Adiciona o vizinho na fila junto com o caminho atualizado
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # Caso não encontre nenhum caminho até o destino
    return None, None, iteracoes


# Cria um mapa de estimativas onde todas as cidades valem 0
# Sem estimativa, o algoritmo procura sem direção (Busca de Custo Uniforme)
h_zero = {c: 0 for c in mapa_romenia}

print('Busca sem heurística (h = 0):')
caminho_zero, custo_zero, iteracoes_zero = busca_a_estrela('Arad', 'Bucharest', h_zero)
print('Caminho:', ' -> '.join(caminho_zero))
print('Custo:', custo_zero, 'km')
print('Iterações:', iteracoes_zero)
print()


# Testa o algoritmo saindo de outras cidades até Bucareste
print('Buscas saindo de Lugoj, Mehadia e Eforie:')
for cidade_origem in ['Lugoj', 'Mehadia', 'Eforie']:
    caminho, custo, iteracoes = busca_a_estrela(cidade_origem, 'Bucharest', heuristica_bucareste)
    print(cidade_origem, '-> Bucharest:', custo, 'km | Iterações:', iteracoes, '| Rota:', ' -> '.join(caminho))
print()


# Compara quantas voltas o laço dá usando a heurística normal e usando zero
print('Comparação de iterações (Arad até Bucharest):')
caminho_normal, custo_normal, iteracoes_normal = busca_a_estrela('Arad', 'Bucharest', heuristica_bucareste)
print('Com heurística (A*):', custo_normal, 'km em', iteracoes_normal, 'iterações')
print('Sem heurística (h=0):', custo_zero, 'km em', iteracoes_zero, 'iterações')
