import numpy as np
import pandas as pd



def enumerar_resultados(tabela):

    resultados = tabela.copy()

    vetor_vitorias = np.zeros(resultados.shape[0])
    vetor_empates = np.zeros(resultados.shape[0])
    vetor_derrotas = np.zeros(resultados.shape[0])

    for i in resultados.index:
        
        resultado_linha_atual = resultados.iloc[i]['Resultado']

        if resultado_linha_atual == 'Vitória':
            vetor_vitorias[i] = 1
        elif resultado_linha_atual == 'Empate':
            vetor_empates[i] = 1
        else:
            vetor_derrotas[i] = 1

    resultados['Vitórias'] = vetor_vitorias
    resultados['Empates'] = vetor_empates
    resultados['Derrotas'] = vetor_derrotas

    return resultados




def freguesAlgoz(tabela,fregues_ou_algoz):

    resultados = enumerar_resultados(tabela)

    colunas_descartadas = resultados.columns[[0,1,2,4,5,-4]]
    resultados.drop(columns=colunas_descartadas,inplace=True)

    vitorias_por_adversario = resultados.groupby('Adversário')['Vitórias'].sum()
    empates_por_adversario = resultados.groupby('Adversário')['Empates'].sum()
    derrotas_por_adversario = resultados.groupby('Adversário')['Derrotas'].sum()
    fin_apl_por_adversario = resultados.groupby('Adversário')['Finalizações Aplicadas'].sum()
    fin_sofr_por_adversario = resultados.groupby('Adversário')['Finalizações Sofridas'].sum()

    resultados_por_adversario = pd.concat({
        'Vitórias': vitorias_por_adversario,
        'Empates': empates_por_adversario,
        'Derrotas': derrotas_por_adversario,
        'Finalizações Aplicadas':fin_apl_por_adversario,
        'Finalizações Sofridas':fin_sofr_por_adversario
    }, axis=1)

    if fregues_ou_algoz == 'Freguês':

        resultados_por_adversario['Saldo de Finalizações'] = resultados_por_adversario['Finalizações Aplicadas'] - resultados_por_adversario['Finalizações Sofridas']
        resultados_por_adversario['Pontuação Freguês'] = 3*resultados_por_adversario['Vitórias'] + resultados_por_adversario['Empates']

        resultados_por_adversario.sort_values(by=['Pontuação Freguês', 'Saldo de Finalizações'],ascending=False,inplace=True)


    else:

        resultados_por_adversario['Saldo de Finalizações'] = resultados_por_adversario['Finalizações Sofridas'] - resultados_por_adversario['Finalizações Aplicadas']
        resultados_por_adversario['Pontuação Algoz'] = 3*resultados_por_adversario['Derrotas'] + resultados_por_adversario['Empates']

        resultados_por_adversario.sort_values(by=['Pontuação Algoz', 'Saldo de Finalizações'],ascending=False,inplace=True)

    dados_fregues_ou_algoz = resultados_por_adversario.head(1)

    nome = dados_fregues_ou_algoz.index[0]
    vit = int(dados_fregues_ou_algoz['Vitórias'].values[0])
    emp = int(dados_fregues_ou_algoz['Empates'].values[0])
    der = int(dados_fregues_ou_algoz['Derrotas'].values[0])

    fa = int(dados_fregues_ou_algoz['Finalizações Aplicadas'].values[0])
    fs = int(dados_fregues_ou_algoz['Finalizações Sofridas'].values[0])

    return nome,vit,emp,der,fa,fs





def confrontos_individuais(tabela,adv_em_questao):

    indices_adv = (tabela['Adversário'] == adv_em_questao).values
    tabela_confrontos = tabela[indices_adv]

    lista_minhas_faixas = tabela_confrontos['Faixa'].unique()
    lista_faixas_adv = tabela_confrontos['Faixa do Adversário'].unique()

    
    minhas_faixas = lista_minhas_faixas[0]
    faixas_adv = lista_faixas_adv[0]

    if len(lista_minhas_faixas) > 1:

        for indice_faixa in range(1,len(lista_minhas_faixas)):

            minhas_faixas += f', {lista_minhas_faixas[indice_faixa]}'

    if len(lista_faixas_adv) > 1:

        for indice_faixa in range(1,len(lista_faixas_adv)):

            faixas_adv += f', {lista_faixas_adv[indice_faixa]}'
    
    fin_aplicadas = tabela_confrontos['Finalizações Aplicadas'].sum()
    fin_sofridas = tabela_confrontos['Finalizações Sofridas'].sum()
    
    tabela_resultados = tabela_confrontos['Resultado'].value_counts()
    vitorias,empates,derrotas = tabela_resultados.get('Vitória',0),tabela_resultados.get('Empate',0),tabela_resultados.get('Derrota',0)

    return minhas_faixas,faixas_adv,fin_aplicadas,fin_sofridas,vitorias,empates,derrotas
