import matplotlib.pyplot as plt
from gerar_estatisticas import *

CORES = ['#00b050', '#f39c12', '#c3281e']

ORDEM_FAIXAS = ['Branca','Cinza','Azul','Roxa','Marrom','Preta']
MESES_ANO = {1:'Jan',
             2:'Fev',
            3:'Mar',
            4:'Abr',
            5:'Mai',
            6:'Jun',
            7:'Jul',
            8:'Ago',
            9:'Set',
            10:'Out',
            11:'Nov',
            12:'Dez'}









def grafico_resultados_tempo(tabela,nome_arquivo,formato='pdf'):

    resultados_tempo = enumerar_resultados(tabela)

    datas = tabela['Data'].values
    meses = datas.astype('datetime64[M]').astype(int) % 12 + 1
    resultados_tempo['Mês'] = meses

    vitorias_tempo = resultados_tempo.groupby('Mês')['Vitórias'].sum()
    empates_tempo = resultados_tempo.groupby('Mês')['Empates'].sum()
    derrotas_tempo = resultados_tempo.groupby('Mês')['Derrotas'].sum()

    resultados_por_mes = pd.concat({
    'Vitórias': vitorias_tempo,
    'Empates': empates_tempo,
    'Derrotas': derrotas_tempo}, axis=1)

    meses_extenso = list()

    for mes in resultados_por_mes.index:

        meses_extenso.append(MESES_ANO.get(mes))


    plt.figure()
    ax = resultados_por_mes.plot.bar(
        color = CORES  # verde, laranja, vermelho
    )

    plt.title('Desempenho ao Longo do Ano', fontsize=14, fontweight='bold')
    plt.xticks(resultados_por_mes.index-10,meses_extenso)
    plt.xlabel('Mês')
    plt.ylabel('Total')
    plt.legend(title='Resultados')
    plt.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'Gráficos/{nome_arquivo}.{formato}')






def grafico_resultados_por_faixa(tabela,nome_arquivo,formato='pdf'):

    resultados = enumerar_resultados(tabela)

    vitorias_por_faixa = resultados.groupby('Faixa do Adversário')['Vitórias'].sum()
    empates_por_faixa = resultados.groupby('Faixa do Adversário')['Empates'].sum()
    derrotas_por_faixa = resultados.groupby('Faixa do Adversário')['Derrotas'].sum()

    resultados_por_faixa = pd.concat({
    'Vitórias': vitorias_por_faixa,
    'Empates': empates_por_faixa,
    'Derrotas': derrotas_por_faixa}, axis=1)


    resultados_por_faixa.index = pd.Categorical(
        resultados_por_faixa.index, 
        categories=ORDEM_FAIXAS, 
        ordered=True
    )
    resultados_por_faixa.sort_index(inplace=True)
    
    plt.figure()
    ax = resultados_por_faixa.plot.bar(
    color=CORES)

    plt.title('Desempenho por Faixa do Adversário', fontsize=14, fontweight='bold')
    plt.xlabel('Faixa do Adversário')
    plt.ylabel('Total')
    plt.legend(title='Resultados')
    plt.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'Gráficos/{nome_arquivo}.{formato}')






def grafico_finalizacoes_por_faixa(tabela,nome_arquivo,formato='pdf'):

    resultados = enumerar_resultados(tabela)

    finalizacoes_aplicadas_por_faixa = resultados.groupby('Faixa do Adversário')['Finalizações Aplicadas'].sum()
    finalizacoes_sofridas_por_faixa = resultados.groupby('Faixa do Adversário')['Finalizações Sofridas'].sum()

    finalizacoes_por_faixa = pd.concat({
    'Finalizações Aplicadas': finalizacoes_aplicadas_por_faixa,
    'Finalizações Sofridas': finalizacoes_sofridas_por_faixa}, axis=1)

    finalizacoes_por_faixa.index = pd.Categorical(
    finalizacoes_por_faixa.index, 
    categories=ORDEM_FAIXAS, 
    ordered=True)


    finalizacoes_por_faixa.sort_index(inplace=True)

    ax = finalizacoes_por_faixa.plot.bar(
    color=[CORES[0],CORES[2]]  # verde, vermelho
    )

    plt.title('Finalizações por Faixa do Adversário', fontsize=14, fontweight='bold')
    plt.xlabel('Faixa do Adversário')
    plt.ylabel('Total')
    plt.legend(title='Resultados')
    plt.grid(axis='y', alpha=0.3)

    # Ajustar layout
    plt.tight_layout()

    plt.savefig(f'Gráficos/{nome_arquivo}.{formato}')





def grafico_finalizações_tempo(tabela,nome_arquivo,formato='pdf'):

    resultados_tempo = enumerar_resultados(tabela)

    datas = tabela['Data'].values
    meses = datas.astype('datetime64[M]').astype(int) % 12 + 1
    resultados_tempo['Mês'] = meses
    

    fa_tempo = resultados_tempo.groupby('Mês')['Finalizações Aplicadas'].sum()
    fs_tempo = resultados_tempo.groupby('Mês')['Finalizações Sofridas'].sum()

    fin_por_mes = pd.concat({
    'Finalizações Aplicadas': fa_tempo,
    'Finalizações Sofridas': fs_tempo,}, axis=1)

    meses_extenso = list()

    for mes in fin_por_mes.index:

        meses_extenso.append(MESES_ANO.get(mes))


    plt.figure()
    ax = fin_por_mes.plot.bar(
    color=[CORES[0],CORES[2]]  # verde, vermelho
    )

    plt.title('Finalizações ao Longo do Ano', fontsize=14, fontweight='bold')
    plt.xticks(fin_por_mes.index-10,meses_extenso)
    plt.xlabel('Mês')
    plt.ylabel('Total')
    plt.legend(title='Resultados')
    plt.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'Gráficos/{nome_arquivo}')





def histogramas(lista,coluna,formato='pdf'):

    if coluna == 'Finalizações Aplicadas':
            
        divisoes = 3
        ticks_x = [0,1,2]
        ticks_y = np.arange(0,50,10)
            

    elif coluna == 'Finalizações Sofridas':

        divisoes = 10
        ticks_x = np.arange(0,10)
        ticks_y = np.arange(0,23,2)

    plt.figure()
    plt.hist(lista, bins=divisoes, color='#3333b3')
    plt.xticks(ticks_x)
    plt.yticks(ticks_y)
    plt.xlabel(coluna)
    plt.ylabel('Frequência')

    plt.savefig(f'Gráficos/Histograma {coluna}.{formato}')