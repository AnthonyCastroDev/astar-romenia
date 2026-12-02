
from mapa import mapa_romenia, heuristica_bucareste

def custo_da_estrada(origem, destino):
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    total = 0
    for i in range(len(caminho) - 1):
        total = total + custo_da_estrada(caminho[i], caminho[i + 1])
    return total


def mostrar_g_h_f(caminho):
    print(f'  {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        print(f'  {cidade:<15} {g:>5} {h:>5} {f:>5}')


por_timisoara = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']

print('Arad -> Bucharest (via Timisoara) custa', custo_do_caminho(por_timisoara), 'km')

print()
print('G (Já andado), H (Quanto falta) e F = g + h')
print()
print('Valores ao longo do caminho:')
mostrar_g_h_f(por_timisoara)

# Ao rodar a tabela, observa-se que f(n) passa de 418 logo em Timisoara (f = 447).


