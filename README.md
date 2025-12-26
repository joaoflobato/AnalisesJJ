# Descrição

Este projeto tem como objetivo mostrar as principais estatísticas dos confrontos no Jiu-Jitsu em determinado ano. Os arquivos fazem uso das bibliotecas numpy, pandas e matplotlib para gerar estatísticas e gráficos a partir da planilha de confrontos. Por fim, o arquvivo **montagem_slides.py** gera as estatísticas e gráficos e os insere em um script de *LaTeX*, que pode ser compilado com o Miktex.

## Gráficos

Nessa pasta são armazenados os gráficos gerados.

## Personagens

Nessa pasta são armazenados os oponentes enfrentados. As imagens são versões de animes, feitas com IA generativa, de cada pessoa.

### Confrontos_Individuais.ipynb

Esse arquivo faz uma análise preliminar dos confrontos com cada adversário.

### Confrontos por faixa.ipynb

Esse arquivo faz uma análise preliminar dos confrontos para cada faixa do adversário.

### Resumo.ipynb

Esse arquivo faz uma análise preliminar de dados mais gerais, como quantidade de vitórias, empates e derrotas, histogramas de finalizações por confronto e a evolução ao longo dos meses do ano.

### Histórico.ods

Essa planilha contém confrontos e seus respectivos resultados a partir de outubro de 2025. Para abrir arquivos .ods com o pandas, é necessário instalar a biblioteca odfpy.

### gerar_estatisticas.py

Esse arquivo contém funções que manipulam as tabelas fornecidas e retornam dados a serem incluídos diretamente no relatório.

### gerar_graficos.py

Esse arquivo contém funções que geram gráficos de barras e histogramas a partir das tabelas fornecidas. Os gráficos gerados são salvos na pasta **Gráficos**.

### gerar_slides.py

Esse arquivo contém funções que geram códigos de *LaTeX* a serem incluídos no arquivo **relatorio.tex**, usando as estatísticas e gráficos previamente gerados.

### montagem_slides.py

Esse é o arquivo principal. Ele gera um dataframe a partir do arquivo **Histórico.ods** gera gráficos com as funções do **gerar_graficos.py**, e por fim, gera um código *LaTeX* a partir dos arquivos **preambulo.txt** e **gerar_slides.py**. Dependendo da configuração do Miktex na sua máquina, o arquivo **relatorio.tex** pode ser compilado automaticamente, gerando o arquivo **relatorio.pdf**.

## preambulo.txt

Esse arquivo contém as configurações e bibliotecas *LaTeX* utilizadas para gerar os slides.

## relatorio.tex

Esse arquivo contém todo o código *LaTeX* gerado pelo arquivo **montagem_slides.py**.
