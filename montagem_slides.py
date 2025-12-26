from gerar_slides import *
from gerar_graficos import *

ano_atual = 2025

tabela = pd.read_excel('Histórico.ods',engine='odf',sheet_name='Treinos')

datas = tabela['Data'].values
pos = datas.astype('datetime64[Y]').astype(int) + 1970 == ano_atual
tabela_deste_ano = tabela.iloc[pos]

lista_fin_aplicadas = tabela_deste_ano['Finalizações Aplicadas']
lista_fin_sofridas = tabela_deste_ano['Finalizações Sofridas']
nome_arquivo = 'relatorio.tex'


grafico_resultados_tempo(tabela_deste_ano,'Resultados no tempo')
grafico_finalizações_tempo(tabela_deste_ano,'Finalizações no tempo')
grafico_finalizacoes_por_faixa(tabela_deste_ano,'Finalizações por faixa')
grafico_resultados_por_faixa(tabela_deste_ano,'Resultados por faixa')



histogramas(lista_fin_aplicadas,'Finalizações Aplicadas')
histogramas(lista_fin_sofridas,'Finalizações Sofridas')



limpar_slides(nome_arquivo)

with open('relatorio.tex', 'a', encoding='utf-8') as arq_destino:

    gerar_preambulo(arq_destino)
    gerar_capa(arq_destino,ano_atual)
    gerar_slide_resumo(arq_destino,tabela_deste_ano,1)
    gerar_slide_resumo(arq_destino,tabela_deste_ano,2)
    gerar_slide_confrontos(arq_destino,tabela_deste_ano)

    fechar_slides(arq_destino)


print('Documento gerado com sucesso!')
