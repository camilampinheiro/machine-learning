"""
Script para gerar o relatório técnico em PDF do Trabalho 2.
Disciplina: T326 - Ciência de Dados
Universidade de Fortaleza (UNIFOR)

Executar após rodar o notebook (que gera as figuras na pasta figures/).
Uso: python gerar_relatorio.py
"""

import os
from fpdf import FPDF, XPos, YPos

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIGURES_DIR = os.path.join(BASE_DIR, 'figures')
RELATORIO_DIR = os.path.join(BASE_DIR, 'relatorio')
os.makedirs(RELATORIO_DIR, exist_ok=True)


class RelatorioPDF(FPDF):

    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=25)
        self._is_capa = False

    def header(self):
        if self._is_capa:
            return
        self.set_font('Helvetica', 'I', 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Trabalho 2: Aprendizado de Máquina - T326 Ciência de Dados - UNIFOR',
                  new_x=XPos.RIGHT, new_y=YPos.TOP, align='L')
        self.ln(12)

    def footer(self):
        if self._is_capa:
            return
        self.set_y(-20)
        self.set_font('Helvetica', 'I', 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f'Página {self.page_no()}',
                  new_x=XPos.RIGHT, new_y=YPos.TOP, align='C')

    def titulo_secao(self, numero, titulo):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(0, 51, 102)
        self.ln(4)
        self.cell(0, 10, f'{numero}. {titulo}',
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L')
        self.set_draw_color(0, 51, 102)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(4)
        self.set_text_color(0, 0, 0)

    def subtitulo(self, texto):
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(0, 51, 102)
        self.ln(2)
        self.cell(0, 8, texto, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L')
        self.ln(1)
        self.set_text_color(0, 0, 0)

    def paragrafo(self, texto):
        self.set_font('Helvetica', '', 11)
        self.multi_cell(0, 7.5, texto)
        self.ln(2)

    def item_lista(self, texto):
        self.set_font('Helvetica', '', 11)
        self.cell(8)
        self.multi_cell(0, 7.5, f'- {texto}')
        self.ln(1)

    def adicionar_figura(self, caminho, legenda, largura=160):
        if os.path.exists(caminho):
            x = (self.w - largura) / 2
            self.image(caminho, x=x, w=largura)
            self.ln(3)
            self.set_font('Helvetica', 'I', 10)
            self.set_text_color(80, 80, 80)
            self.multi_cell(0, 6, legenda, align='C')
            self.set_text_color(0, 0, 0)
            self.ln(4)
        else:
            self.set_font('Helvetica', 'I', 11)
            self.cell(0, 8, f'[Figura não encontrada: {caminho}]',
                      new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
            self.ln(4)

    def label_negrito(self, texto):
        self.set_font('Helvetica', 'B', 11)
        self.cell(0, 8, texto, new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def gerar_capa(pdf):
    pdf._is_capa = True
    pdf.add_page()
    pdf.ln(35)

    pdf.set_font('Helvetica', 'B', 20)
    pdf.set_text_color(0, 51, 102)
    pdf.multi_cell(0, 11, 'Trabalho 2: Aprendizado de Máquina', align='C')
    pdf.ln(2)
    pdf.set_font('Helvetica', 'B', 16)
    pdf.multi_cell(0, 10, 'Previsão de Preço de Veículos (AutoScout Data)', align='C')

    pdf.ln(10)
    pdf.set_draw_color(0, 51, 102)
    pdf.line(50, pdf.get_y(), pdf.w - 50, pdf.get_y())
    pdf.ln(12)

    pdf.set_font('Helvetica', '', 14)
    pdf.set_text_color(0, 0, 0)
    for t in ['T326 - Ciência de Dados', 'Prof. Rilder de Sousa Pires',
              'Universidade de Fortaleza - UNIFOR']:
        pdf.cell(0, 8, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.ln(3)
    pdf.set_font('Helvetica', 'I', 12)

    pdf.ln(15)
    pdf.line(60, pdf.get_y(), pdf.w - 60, pdf.get_y())
    pdf.ln(12)

    pdf.set_font('Helvetica', 'B', 13)
    pdf.cell(0, 8, 'Integrantes da Equipe', new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
    pdf.ln(5)
    pdf.set_font('Helvetica', '', 13)
    for nome, mat in [('Camila Martins', '2310286'), ('Ricardo Temporal', '2310292'),
                      ('Alvaro Araujo', '2510552')]:
        pdf.cell(0, 8, f'{nome} - Matrícula: {mat}',
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        pdf.ln(1)

    pdf.ln(15)
    pdf.set_font('Helvetica', '', 12)
    pdf.cell(0, 8, 'Maio de 2026', new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
    pdf._is_capa = False


def gerar_introducao(pdf):
    pdf.add_page()
    pdf.titulo_secao(1, 'INTRODUÇÃO')
    pdf.paragrafo(
        'O mercado de veículos usados movimenta bilhões de euros anualmente na Europa, '
        'e a precificação adequada é fundamental tanto para vendedores quanto para compradores. '
        'A capacidade de prever com precisão o preço de um veículo com base em suas '
        'características técnicas representa uma aplicação prática e relevante de técnicas '
        'de aprendizado de máquina, com impacto direto para plataformas de venda online, '
        'concessionárias, seguradoras e consumidores.'
    )
    pdf.paragrafo(
        'Neste trabalho, abordamos o problema de previsão de preços de veículos usados como '
        'uma tarefa de regressão, utilizando o dataset AutoScout Data, disponível no Kaggle. '
        'O dataset contém aproximadamente 15.900 registros de veículos anunciados na plataforma '
        'AutoScout24, incluindo características como potência, quilometragem, idade, tipo de '
        'combustível, tipo de câmbio, entre outras.'
    )
    pdf.subtitulo('Objetivo Geral')
    pdf.paragrafo(
        'Desenvolver e comparar modelos de aprendizado de máquina para prever o preço de '
        'veículos usados a partir de suas características técnicas, identificando o modelo '
        'mais adequado para este problema.'
    )
    pdf.subtitulo('Objetivos Específicos')
    pdf.item_lista('Realizar uma análise exploratória completa do dataset, identificando '
                   'padrões, correlações e distribuições relevantes.')
    pdf.item_lista('Aplicar técnicas de pré-processamento adequadas, incluindo tratamento '
                   'de valores ausentes, outliers e codificação de variáveis categóricas.')
    pdf.item_lista('Treinar e avaliar três modelos de regressão: Regressão Linear, '
                   'Random Forest e Gradient Boosting.')
    pdf.item_lista('Comparar o desempenho dos modelos usando métricas padrão (R², MAE, RMSE) '
                   'e identificar o mais adequado.')
    pdf.subtitulo('Metodologia')
    pdf.paragrafo(
        'A metodologia segue o pipeline clássico de ciência de dados: (1) carregamento e '
        'inspeção dos dados, (2) análise exploratória com visualizações, (3) pré-processamento '
        '(tratamento de ausentes, outliers, encoding, scaling), (4) divisão treino/teste com '
        'prevenção de data leakage, (5) treinamento de três modelos de regressão, e '
        '(6) avaliação comparativa dos resultados.'
    )


def gerar_dataset(pdf):
    pdf.titulo_secao(2, 'DATASET')
    pdf.paragrafo(
        'O dataset utilizado é o AutoScout Data, disponível no Kaggle '
        '(https://www.kaggle.com/datasets/mexwell/autoscout-data). Contém dados de veículos '
        'usados anunciados na plataforma AutoScout24, uma das maiores plataformas de venda '
        'de veículos da Europa.'
    )
    pdf.subtitulo('Características Gerais')
    pdf.item_lista('Número de registros: ~15.915 veículos')
    pdf.item_lista('Número de variáveis: 23 (incluindo a variável alvo)')
    pdf.item_lista('Tipo de problema: Regressão')
    pdf.item_lista('Variável alvo: price (preço do veículo em euros)')
    pdf.item_lista('Origem: Plataforma AutoScout24 (mercado europeu)')

    pdf.subtitulo('Principais Variáveis')
    pdf.set_font('Helvetica', 'B', 10)
    col_w = [40, 25, 100]
    for i, h in enumerate(['Variável', 'Tipo', 'Descrição']):
        pdf.cell(col_w[i], 7, h, border=1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C')
    pdf.ln()
    pdf.set_font('Helvetica', '', 9)
    variaveis = [
        ('make_model', 'Categórica', 'Marca e modelo do veículo'),
        ('body_type', 'Categórica', 'Tipo de carroceria'),
        ('price', 'Numérica', 'Preço do veículo (EUR) - ALVO'),
        ('km', 'Numérica', 'Quilometragem (km rodados)'),
        ('Fuel', 'Categórica', 'Tipo de combustível'),
        ('age', 'Numérica', 'Idade do veículo (anos)'),
        ('hp_kW', 'Numérica', 'Potência do motor (kW)'),
        ('Gearing_Type', 'Categórica', 'Tipo de câmbio'),
        ('Displacement_cc', 'Numérica', 'Cilindrada (cm³)'),
        ('Weight_kg', 'Numérica', 'Peso do veículo (kg)'),
        ('cons_comb', 'Numérica', 'Consumo combinado (L/100km)'),
    ]
    for var, tipo, desc in variaveis:
        pdf.cell(col_w[0], 6, var, border=1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='L')
        pdf.cell(col_w[1], 6, tipo, border=1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C')
        pdf.cell(col_w[2], 6, desc, border=1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='L')
        pdf.ln()
    pdf.ln(4)
    pdf.paragrafo(
        'O dataset também inclui colunas com listas textuais de opcionais '
        '(Comfort_Convenience, Entertainment_Media, Safety_Security), que foram removidas '
        'durante o pré-processamento por complexidade de codificação.'
    )


def gerar_analise(pdf):
    pdf.add_page()
    pdf.titulo_secao(3, 'ANÁLISE E PRÉ-PROCESSAMENTO')

    pdf.subtitulo('3.1 Análise Exploratória')
    pdf.paragrafo(
        'A análise exploratória revelou aspectos fundamentais sobre a distribuição e as '
        'relações entre as variáveis. Foram geradas cinco visualizações estratégicas.'
    )

    pdf.adicionar_figura(
        os.path.join(FIGURES_DIR, 'figura1_distribuicao_preco.png'),
        'Figura 1: Distribuição dos preços dos veículos no dataset.'
    )
    pdf.paragrafo(
        'A distribuição dos preços é assimétrica à direita, com a maioria dos veículos '
        'concentrados entre 5.000 e 25.000 EUR. A média é superior à mediana, confirmando '
        'a presença de veículos de alto valor que puxam a distribuição.'
    )

    pdf.adicionar_figura(
        os.path.join(FIGURES_DIR, 'figura2_heatmap_correlacao.png'),
        'Figura 2: Heatmap de correlação entre as variáveis numéricas.'
    )
    pdf.paragrafo(
        'O heatmap revela que hp_kW (potência) tem a correlação positiva mais forte com o '
        'preço. Variáveis como age e km apresentam correlação negativa, refletindo a '
        'depreciação. Multicolinearidade foi identificada entre hp_kW, Weight_kg e '
        'Displacement_cc.'
    )

    pdf.add_page()
    pdf.adicionar_figura(
        os.path.join(FIGURES_DIR, 'figura3_scatter_correlacoes.png'),
        'Figura 3: Scatterplots das variáveis mais correlacionadas com price.'
    )
    pdf.paragrafo(
        'A potência apresenta relação positiva clara com o preço, enquanto a '
        'quilometragem mostra relação negativa. Ambas apresentam dispersão considerável, '
        'indicando influência de múltiplos fatores.'
    )

    pdf.adicionar_figura(
        os.path.join(FIGURES_DIR, 'figura4_boxplots_outliers.png'),
        'Figura 4: Boxplots para detecção de outliers.'
    )
    pdf.paragrafo(
        'Outliers foram identificados em todas as variáveis numéricas principais. '
        'Optou-se pelo clipping com IQR, limitando valores extremos sem remover registros.'
    )

    pdf.adicionar_figura(
        os.path.join(FIGURES_DIR, 'figura5_preco_por_fuel.png'),
        'Figura 5: Média de preço por tipo de combustível.'
    )
    pdf.paragrafo(
        'Veículos elétricos e híbridos apresentam preços médios mais altos. Gasolina e '
        'diesel dominam em volume, com preços intermediários.'
    )

    pdf.add_page()
    pdf.subtitulo('3.2 Pré-processamento')

    pdf.label_negrito('Remoção de Colunas')
    pdf.paragrafo(
        'Foram removidas colunas de texto livre (listas de opcionais), a coluna "vat" '
        '(informação fiscal) e "make_model" (substituída pela marca extraída). '
        'A marca foi extraída e categorias com menos de 100 registros foram agrupadas em "Other".'
    )
    pdf.label_negrito('Valores Ausentes')
    pdf.paragrafo(
        'O dataset não apresentou valores ausentes, dispensando tratamento adicional.'
    )
    pdf.label_negrito('Duplicatas')
    pdf.paragrafo(
        'Foram identificadas e removidas linhas duplicadas após a seleção e simplificação '
        'das variáveis, evitando que registros repetidos influenciassem a avaliação dos '
        'modelos.'
    )
    pdf.label_negrito('Outliers')
    pdf.paragrafo(
        'Outliers nas features numéricas foram tratados com clipping usando o método IQR '
        '(Interquartile Range). Para evitar vazamento de dados, os limites foram calculados '
        'apenas no conjunto de treino e depois aplicados ao treino e ao teste. A variável '
        'alvo price foi preservada sem clipping.'
    )
    pdf.label_negrito('Codificação de Variáveis Categóricas')
    pdf.paragrafo(
        'One-Hot Encoding foi aplicado às variáveis categóricas com drop_first=True '
        'para evitar multicolinearidade perfeita. Variável "make" foi simplificada '
        'agrupando marcas com poucos registros.'
    )
    pdf.label_negrito('Normalização')
    pdf.paragrafo(
        'StandardScaler foi aplicado para padronizar as features (média=0, desvio=1), '
        'importante para a Regressão Linear.'
    )
    pdf.label_negrito('Prevenção de Data Leakage')
    pdf.paragrafo(
        'A divisão treino/teste (80/20) foi realizada ANTES do encoding e scaling. '
        'O fit do StandardScaler foi feito exclusivamente no treino, e o transform '
        'aplicado em ambos os conjuntos. Isso garante que nenhuma informação do '
        'teste influencie o treinamento.'
    )


def gerar_modelagem(pdf):
    pdf.add_page()
    pdf.titulo_secao(4, 'MODELAGEM')
    pdf.paragrafo(
        'Foram treinados três modelos de regressão para prever o preço dos veículos, '
        'cobrindo abordagens de complexidade crescente.'
    )
    pdf.subtitulo('4.1 Regressão Linear (Baseline)')
    pdf.paragrafo(
        'A Regressão Linear modela a relação como combinação linear: '
        'y = b0 + b1*x1 + ... + bn*xn. É o modelo mais simples e interpretável, '
        'servindo como baseline. Assume linearidade, o que pode limitar sua capacidade '
        'com relações não-lineares.'
    )
    pdf.subtitulo('4.2 Random Forest Regressor')
    pdf.paragrafo(
        'Ensemble que combina múltiplas árvores de decisão treinadas em subconjuntos '
        'aleatórios (bagging). Captura relações não-lineares, é robusto a outliers e '
        'multicolinearidade. Foram utilizadas 100 árvores (n_estimators=100).'
    )
    pdf.subtitulo('4.3 Gradient Boosting Regressor')
    pdf.paragrafo(
        'Constrói árvores sequencialmente, cada uma corrigindo erros residuais da anterior. '
        'Utiliza o gradiente da função de perda para guiar a construção. Geralmente '
        'produz excelentes resultados em dados tabulares. Foram utilizadas 100 árvores.'
    )
    pdf.subtitulo('4.4 Estratégia de Treinamento')
    pdf.item_lista('Divisão treino/teste: 80% treino, 20% teste.')
    pdf.item_lista('Semente aleatória: random_state=42 para reprodutibilidade.')
    pdf.item_lista('Prevenção de data leakage: encoding e scaling após a divisão.')
    pdf.item_lista('Métricas calculadas em treino e teste para diagnosticar overfitting.')


def gerar_resultados(pdf):
    pdf.add_page()
    pdf.titulo_secao(5, 'RESULTADOS')
    pdf.paragrafo(
        'Os três modelos foram avaliados com R², MAE e RMSE, calculados em treino e teste '
        'para análise de desempenho e overfitting.'
    )
    pdf.subtitulo('5.1 Tabela Comparativa')
    pdf.set_font('Helvetica', 'B', 9)
    col_w = [43, 22, 22, 31, 31, 31]
    headers = ['Modelo', 'R² Treino', 'R² Teste', 'MAE Teste', 'RMSE Teste', 'Diagnóstico']
    for i, h in enumerate(headers):
        pdf.cell(col_w[i], 7, h, border=1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C')
    pdf.ln()
    pdf.set_font('Helvetica', '', 8)
    linhas = [
        ('Regressão Linear', '0,8386', '0,8451', '2.004,14 EUR', '2.902,69 EUR', 'Boa generalização'),
        ('Random Forest', '0,9896', '0,9383', '1.108,01 EUR', '1.831,47 EUR', 'Melhor R² teste'),
        ('Gradient Boosting', '0,9168', '0,9126', '1.476,73 EUR', '2.179,85 EUR', 'Boa generalização'),
    ]
    for linha in linhas:
        for i, valor in enumerate(linha):
            pdf.cell(col_w[i], 7, valor, border=1, new_x=XPos.RIGHT, new_y=YPos.TOP, align='C')
        pdf.ln()
    pdf.ln(4)
    pdf.paragrafo(
        'O Random Forest apresentou o melhor desempenho no conjunto de teste, com R² = '
        '0,9383, MAE = 1.108,01 EUR e RMSE = 1.831,47 EUR. A Regressão Linear serviu como '
        'baseline e teve desempenho inferior, indicando que relações não-lineares são '
        'relevantes para o problema.'
    )
    pdf.subtitulo('5.2 Análise do Melhor Modelo')
    pdf.paragrafo(
        'O melhor modelo foi o Random Forest Regressor. Apesar de apresentar overfitting '
        'moderado (R² de treino maior que o R² de teste), ele obteve a menor média de erro '
        'absoluto no teste e a maior capacidade preditiva entre os modelos avaliados.'
    )
    pdf.subtitulo('5.3 Análise de Overfitting')
    pdf.paragrafo(
        'A comparação entre métricas de treino e teste revela:'
    )
    pdf.item_lista(
        'Regressão Linear: Menor diferença treino/teste, boa generalização, '
        'mas desempenho geral inferior.'
    )
    pdf.item_lista(
        'Random Forest: Possível overfitting moderado (R² alto no treino), '
        'mas ainda com bom desempenho no teste.'
    )
    pdf.item_lista(
        'Gradient Boosting: Bom equilíbrio entre capacidade preditiva e generalização.'
    )
    pdf.subtitulo('5.4 Importância das Features')
    pdf.paragrafo(
        'A análise de importância revelou que hp_kW (potência), age (idade), km '
        '(quilometragem), Weight_kg (peso) e Displacement_cc (cilindrada) são as '
        'variáveis mais relevantes. Esses resultados são consistentes com a análise '
        'exploratória e fazem sentido no contexto do mercado automotivo.'
    )


def gerar_conclusao(pdf):
    pdf.add_page()
    pdf.titulo_secao(6, 'CONCLUSÃO')
    pdf.subtitulo('Principais Resultados')
    pdf.paragrafo(
        'Este trabalho desenvolveu e comparou três modelos de aprendizado de máquina '
        'para prever o preço de veículos usados com ~15.900 registros do AutoScout24. '
        'O Random Forest Regressor apresentou o melhor resultado no teste, com R² = '
        '0,9383, confirmando que relações não-lineares são importantes para explicar '
        'o preço dos veículos.'
    )
    pdf.subtitulo('Aprendizados')
    pdf.item_lista('A análise exploratória é fundamental para entender os dados antes '
                   'da modelagem.')
    pdf.item_lista('A prevenção de data leakage é crítica para métricas confiáveis.')
    pdf.item_lista('Modelos baseados em árvores são robustos e versáteis para dados '
                   'tabulares.')
    pdf.item_lista('A importância das features ajuda a interpretar e validar os modelos.')
    pdf.subtitulo('Limitações')
    pdf.item_lista('Dados de uma plataforma específica (AutoScout24), possível viés '
                   'geográfico europeu.')
    pdf.item_lista('Opcionais do veículo não foram utilizados por complexidade de encoding.')
    pdf.item_lista('Não foram realizados tuning de hiperparâmetros ou validação cruzada.')
    pdf.item_lista('Tratamento de outliers por clipping pode distorcer padrões de veículos '
                   'de luxo.')
    pdf.subtitulo('Trabalhos Futuros')
    pdf.item_lista('Otimização de hiperparâmetros com GridSearchCV ou RandomizedSearchCV.')
    pdf.item_lista('Validação cruzada k-fold para avaliação mais robusta.')
    pdf.item_lista('Feature engineering: contar opcionais como features numéricas.')
    pdf.item_lista('Experimentar XGBoost, LightGBM ou redes neurais.')
    pdf.item_lista('Aplicar log-transformação no preço para lidar com assimetria.')


def gerar_referencias(pdf):
    pdf.titulo_secao(7, 'REFERÊNCIAS')
    refs = [
        '[1] mexwell (2023). AutoScout Data. Kaggle. '
        'Disponível em: https://www.kaggle.com/datasets/mexwell/autoscout-data',
        '[2] Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. '
        'Journal of Machine Learning Research, 12, pp. 2825-2830.',
        '[3] Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32. Springer.',
        '[4] Friedman, J.H. (2001). Greedy Function Approximation: A Gradient Boosting '
        'Machine. Annals of Statistics, 29(5), 1189-1232.',
        '[5] James, G., Witten, D., Hastie, T., & Tibshirani, R. (2013). An Introduction '
        'to Statistical Learning. Springer.',
        '[6] Géron, A. (2019). Hands-On Machine Learning with Scikit-Learn, Keras, and '
        "TensorFlow. 2nd Edition. O'Reilly Media.",
        '[7] AutoScout24 (2024). Plataforma de venda de veículos. '
        'Disponível em: https://www.autoscout24.com',
    ]
    for ref in refs:
        pdf.set_font('Helvetica', '', 11)
        pdf.multi_cell(0, 6.5, ref)
        pdf.ln(3)


def main():
    print('Gerando relatório técnico em PDF...')
    pdf = RelatorioPDF()
    pdf.set_margins(25, 20, 25)

    gerar_capa(pdf)
    gerar_introducao(pdf)
    gerar_dataset(pdf)
    gerar_analise(pdf)
    gerar_modelagem(pdf)
    gerar_resultados(pdf)
    gerar_conclusao(pdf)
    gerar_referencias(pdf)

    caminho_pdf = os.path.join(RELATORIO_DIR, 'relatorio_tecnico.pdf')
    pdf.output(caminho_pdf)
    print(f'Relatório gerado com sucesso: {caminho_pdf}')
    print(f'Total de páginas: {pdf.page_no()} (incluindo capa)')


if __name__ == '__main__':
    main()
