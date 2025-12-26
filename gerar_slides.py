import os
from gerar_estatisticas import *

def limpar_slides(nome_arquivo):

    with open(nome_arquivo, 'w', encoding='utf-8') as arq_destino:
            arq_destino.write('')

def gerar_preambulo(arq_destino):

    with open('preambulo.txt', 'r', encoding='utf-8') as arq_origem:
        for linha in arq_origem:
            linha = linha.strip()
            arq_destino.write(f'{linha}\n')

def gerar_capa(arq_destino,ano_atual):
     
    capa_slides = '\\title[Jiu-Jitsu em '+str(ano_atual)+']{\\textbf{Lutas de Jiu-Jitsu em '+str(ano_atual)+'}}\n'\
    '\\author[Lobato J.F.C.]{\\textbf{João Felipe C. Lobato (Russo)}\\\\ }\n'\
    '\\institute[GB-Leblon]{Academia Gracie Barra Leblon}\n'\
    '\\date{Dezembro, '+str(ano_atual)+'}\n'\
    '\\begin{document}\n'\
    '\\begin{frame}\n'\
    '\\maketitle\n'\
    '\\end{frame}\n'\
    
    arq_destino.write(capa_slides)




def gerar_slide_resumo(arq_destino,tabela,enumeracao):
    
    if enumeracao == 1:

        resultados = tabela['Resultado']
        derrotas, empates, vitorias = resultados.value_counts().values
        fin_aplicadas = tabela['Finalizações Aplicadas'].sum()
        fin_sofridas = tabela['Finalizações Sofridas'].sum()

        lista_fin_aplicadas = tabela['Finalizações Aplicadas']
        lista_fin_sofridas = tabela['Finalizações Sofridas']

        media_fa = lista_fin_aplicadas.mean()
        media_fa_str = f'{media_fa:.2f}'

        dp_fa = lista_fin_aplicadas.std()
        dp_fa_str = f'{dp_fa:.2f}'

        media_fs = lista_fin_sofridas.mean()
        media_fs_str = f'{media_fs:.2f}'

        dp_fs = lista_fin_sofridas.std()
        dp_fs_str = f'{dp_fs:.2f}'

        nome_fr,vit_fr,emp_fr,der_fr,fa_fr,fs_fr = freguesAlgoz(tabela,'Freguês')
        nome_al,vit_al,emp_al,der_al,fa_al,fs_al = freguesAlgoz(tabela,'Algoz')

        slide_atual = '\\begin{frame}{Resumo}\n'\
        '\\begin{center}\n'\
        '\\textcolor{mygreen}{Vitórias: '+str(vitorias)+'} \\hspace{2cm} \\textcolor{myorange}{Empates: '+str(empates)+'} \\hspace{2cm} \\textcolor{myred}{Derrotas: '+str(derrotas)+'}\n'\
        '\\end{center}\n'\
        '\\begin{center}\n'\
        '\\textcolor{mygreen}{Finalizações Aplicadas: '+str(fin_aplicadas)+'} \\hspace{2cm} \\textcolor{myred}{Finalizações Sofridas: '+str(fin_sofridas)+'}\n'\
        '\\end{center}\n'\
        '\\begin{columns}\n'\
        '\\begin{column}{0.5\\textwidth}\n'\
        '\\begin{center}\n'\
        '\\includegraphics[scale=0.35]{Gráficos/Histograma Finalizações Aplicadas.pdf}\n'\
        '\\end{center}\n'\
        '\\[ \\mu ='+media_fa_str+' \\hspace{1cm} \\sigma = '+dp_fa_str+' \\]\n'\
        '\\end{column}\n'\
        '\\begin{column}{0.5\\textwidth}\n'\
        '\\begin{center}\n'\
        '\\includegraphics[scale=0.35]{Gráficos/Histograma Finalizações Sofridas.pdf}\n'\
        '\\end{center}\n'\
        '\\[ \\mu ='+media_fs_str+' \\hspace{1cm} \\sigma = '+dp_fs_str+' \\]\n'\
        '\\end{column}\n'\
        '\\end{columns}\n'\
        '\\begin{center}\n'\
        'Maior Freguês: \\textbf{'+nome_fr+'}\\hspace{0.5cm} \\textcolor{mygreen}{V: '+str(vit_fr)+'} \\hspace{0.5cm} \\textcolor{myorange}{E: '+str(emp_fr)+'} \\hspace{0.5cm} \\textcolor{myred}{D: '+str(der_fr)+'} \\hspace{0.5cm}\\textcolor{mygreen}{FA: '+str(fa_fr)+'} \\hspace{0.5cm} \\textcolor{myred}{FS: '+str(fs_fr)+'} \\\\ \n'\
        'Maior Algoz: \\textbf{'+nome_al+'}\\hspace{0.5cm} \\textcolor{mygreen}{V: '+str(vit_al)+'} \\hspace{0.5cm} \\textcolor{myorange}{E: '+str(emp_al)+'} \\hspace{0.5cm} \\textcolor{myred}{D: '+str(der_al)+'} \\hspace{0.5cm}\\textcolor{mygreen}{FA: '+str(fa_al)+'} \\hspace{0.5cm} \\textcolor{myred}{FS: '+str(fs_al)+'}\n'\
        '\\end{center}\n'\
        '\\end{frame}\n'\
    
    else:

        slide_atual = '\\begin{frame}{Resumo}\n'\
        '\\begin{center}\n'\
        '\\includegraphics[scale=0.325]{Gráficos/Resultados no tempo.pdf}\n'\
        '\\includegraphics[scale=0.325]{Gráficos/Finalizações no tempo.pdf}\n'\
        '\\end{center}\n'\
        '\\begin{center}\n'\
        '\\includegraphics[scale=0.325]{Gráficos/Resultados por faixa.pdf}\n'\
        '\\includegraphics[scale=0.325]{Gráficos/Finalizações por faixa.pdf}\n'\
        '\\end{center}\n'\
        '\\end{frame}\n'\

    arq_destino.write(slide_atual)




def gerar_slide_confrontos(arq_destino,tabela):
    

    adversarios = list(tabela['Adversário'].unique())
    adversarios.sort()


    nomes_com_foto = os.listdir("Personagens")

    for adversario_atual in adversarios:


        if f'{adversario_atual}.png' in nomes_com_foto:
            foto_adversario = f'{adversario_atual}.png'
            comando_foto = '\\includegraphics[scale=0.08]{Personagens/'+foto_adversario+'}\n'
        else:
            comando_foto = '\\includegraphics[scale=0.3]{Personagens/Sem foto.png}\n'
        
        minhas_faixas,faixas_adv,fin_aplicadas,fin_sofridas,vitorias,empates,derrotas = confrontos_individuais(tabela,adversario_atual)


        slide_atual = '\\begin{frame}{Russo VS '+adversario_atual+'}\n'\
        '\\begin{columns}\n'\
        '\\begin{column}{0.5\\textwidth}\n'\
        '\\begin{center}\n'\
        '\\includegraphics[scale=0.08]{Personagens/Eu.png}\n'\
        '\\end{center}\n'\
        '\\begin{center}\n'\
        '\\textbf{Faixa(s):} '+minhas_faixas+'\n'\
        '\\end{center}\n'\
        '\\end{column}\n'\
        '\\begin{column}{0.5\\textwidth}\n'\
        '\\begin{center}\n'+comando_foto+'\\end{center}\n'\
        '\\begin{center}\n'\
        '\\textbf{Faixa(s):} '+faixas_adv+'\n'\
        '\\end{center}\n'\
        '\\end{column}\n'\
        '\\end{columns}\n'\
        '\\begin{center}\n'\
        '\\textcolor{mygreen}{Vitórias: '+str(vitorias)+'} \\hspace{2cm} \\textcolor{myorange}{Empates: '+str(empates)+'} \\hspace{2cm} \\textcolor{myred}{Derrotas: '+str(derrotas)+'}\n'\
        '\\end{center}\n'\
        '\\begin{center}\n'\
        '\\textcolor{mygreen}{Finalizações Aplicadas: '+str(fin_aplicadas)+'} \\hspace{2cm} \\textcolor{myred}{Finalizações Sofridas: '+str(fin_sofridas)+'}\n'\
        '\\end{center}\n'\
        '\\end{frame}\n'\
        
        arq_destino.write(slide_atual)


def fechar_slides(arq_destino):
     
    arq_destino.write('\\end{document}\n')
