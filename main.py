import pandas as pd
import numpy as np
import random

#CONFIGURAÇÕES E CARREGAMENTO
ARQUIVO = 'entrada_produtos_natal.xlsx'
P_MAX = 700 
K = 10 
ITERACOES_GRASP = 100
ALPHA = 0.2 

def carregar_dados(caminho):
    try:
        df_precos = pd.read_excel(caminho, sheet_name='Precos')
        precos = df_precos.iloc[:, 1].values.astype(float) 
        
        df_afinidade = pd.read_excel(caminho, sheet_name='Afinidade')
        matriz = df_afinidade.iloc[:, 1:].values.astype(float)
        
        return precos, matriz
    except Exception as e:
        print(f"Erro ao carregar o Excel: {e}")
        return None, None

def calcular_harmonia(solucao, matriz):
    """Calcula a soma das combinações Cij para os itens selecionados."""
    score = 0
    n = len(solucao)
    for i in range(n):
        for j in range(i + 1, n):
            score += matriz[solucao[i]][solucao[j]]
    return score

def solucao_base(precos, p_max, k):
    """Seleciona sequencialmente os primeiros que cabem no kit."""
    selecionados = []
    for i in range(len(precos)):
        if sum(precos[p] for p in selecionados) + precos[i] <= p_max:
            selecionados.append(i)
        if len(selecionados) == k: break
    return selecionados

#CONSTRUTIVA RANDOMIZADA (Inspirada no TCC)
def construir_solucao(precos, matriz, p_max, k, alpha):
    selecionados = []
    num_produtos = len(precos)
    
    pares = []
    for i in range(num_produtos):
        for j in range(i + 1, num_produtos):
            if precos[i] + precos[j] <= p_max:
                pares.append((matriz[i][j], (i, j)))
    
    pares.sort(key=lambda x: x[0], reverse=True)
    lrc_idx = max(1, int(len(pares) * alpha))
    _, par_escolhido = random.choice(pares[:lrc_idx])
    selecionados.extend(par_escolhido)
    
    # Adição incremental por Densidade (Harmonia/Preço) conforme sugerido no TCC
    while len(selecionados) < k:
        candidatos = []
        custo_atual = sum(precos[p] for p in selecionados)
        
        for i in range(num_produtos):
            if i not in selecionados and custo_atual + precos[i] <= p_max:
                ganho = sum(matriz[i][s] for s in selecionados)
                densidade = ganho / precos[i] if precos[i] > 0 else ganho
                candidatos.append((densidade, i))
        
        if not candidatos: break
        
        candidatos.sort(key=lambda x: x[0], reverse=True)
        lrc_tam = max(1, int(len(candidatos) * alpha))
        _, escolhido = random.choice(candidatos[:lrc_tam])
        selecionados.append(escolhido)
        
    return selecionados

#BUSCA LOCAL
def busca_local(solucao, precos, matriz, p_max):
    melhor_sol = list(solucao)
    melhor_score = calcular_harmonia(melhor_sol, matriz)
    num_produtos = len(precos)
    melhorou = True
    
    while melhorou:
        melhorou = False
        fora = [p for p in range(num_produtos) if p not in melhor_sol]
        
        for i in range(len(melhor_sol)):
            for p_fora in fora:
                nova_sol = list(melhor_sol)
                nova_sol[i] = p_fora
                
                custo = sum(precos[p] for p in nova_sol)
                if custo <= p_max:
                    novo_score = calcular_harmonia(nova_sol, matriz)
                    if novo_score > melhor_score:
                        melhor_score = novo_score
                        melhor_sol = nova_sol
                        melhorou = True
                        break
            if melhorou: break
            
    return melhor_sol

#GRASP
def executar_otimizacao():
    p, m = carregar_dados(ARQUIVO)
    if p is None: return

    melhor_global_sol = []
    melhor_global_score = -1
    
    melhor_const_sol = []
    melhor_const_score = -1

    print(f"Iniciando {ITERACOES_GRASP} iterações de busca...")

    for i in range(ITERACOES_GRASP):
        sol_c = construir_solucao(p, m, P_MAX, K, ALPHA)
        score_c = calcular_harmonia(sol_c, m)
        
        if score_c > melhor_const_score:
            melhor_const_score = score_c
            melhor_const_sol = list(sol_c)

        sol_l = busca_local(sol_c, p, m, P_MAX)
        score_l = calcular_harmonia(sol_l, m)

        if score_l > melhor_global_score:
            melhor_global_score = score_l
            melhor_global_sol = list(sol_l)

    res_base = solucao_base(p, P_MAX, K)

    print("\n" + "="*50)
    print("      RELATÓRIO FINAL DE OTIMIZAÇÃO (GRASP)")
    print("="*50)

    print(f"\n[1] MELHOR HEURÍSTICA CONSTRUTIVA:")
    print(f"Itens: {melhor_const_sol}")
    print(f"Harmonia: {melhor_const_score:.2f} | Custo: R$ {sum(p[i] for i in melhor_const_sol):.2f}")

    print(f"\n[2] MELHOR HEURÍSTICA DE BUSCA (Refinado):")
    print(f"Itens: {melhor_global_sol}")
    print(f"Harmonia: {melhor_global_score:.2f} | Custo: R$ {sum(p[i] for i in melhor_global_sol):.2f}")
    
    print(f"\n[3] RESULTADO INICIAL (Sem Inteligência):")
    print(f"Itens: {res_base}")
    print(f"Harmonia: {calcular_harmonia(res_base, m):.2f} | Custo: R$ {sum(p[i] for i in res_base):.2f}")
    
    melhoria = (melhor_global_score / calcular_harmonia(res_base, m) - 1) * 100
    print(f"\n" + "*"*50)
    print(f"MELHORIA TOTAL ALCANÇADA: {melhoria:.2f}%")
    print("*"*50)

if __name__ == "__main__":
    executar_otimizacao()