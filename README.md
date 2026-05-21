# Trabalho 2: Aprendizado de Máquina - Previsão de Preço de Veículos (AutoScout Data)

## Descrição

Projeto de aprendizado de máquina para prever o preço de veículos usados com base em suas características técnicas, utilizando o dataset **AutoScout Data** do Kaggle. Trata-se de um problema de **regressão**, onde a variável alvo é o preço (`price`) dos veículos anunciados na plataforma AutoScout24.

Três modelos foram treinados e comparados: Regressão Linear, Random Forest Regressor e Gradient Boosting Regressor.

## Disciplina

- **Disciplina:** T326 - Ciência de Dados
- **Professor:** Rilder de Sousa Pires
- **Instituição:** Universidade de Fortaleza (UNIFOR)

## Integrantes da Equipe

| Nome | Matrícula |
|---|---|
| Camila Martins | 2310286 |
| Ricardo Temporal | 2310292 |
| Alvaro Araujo | 2510552 |

## Estrutura do Repositório

```
machine-learning/
├── notebooks/
│   └── analise_completa.ipynb    # Notebook Jupyter com análise completa
├── relatorio/
│   └── relatorio_tecnico.pdf     # Relatório técnico em PDF
├── data/
│   └── autoscout.csv             # Dataset AutoScout (baixar do Kaggle)
├── figures/
│   └── (figuras geradas pelo notebook)
├── gerar_relatorio.py            # Script para gerar o PDF do relatório
├── README.md                     # Este arquivo
└── requirements.txt              # Dependências do projeto
```

## Como Executar

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd machine-learning
```

### 2. Criar ambiente virtual (recomendado)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Download do Dataset

**Opção A — Automático (via kagglehub):**
O notebook tenta baixar automaticamente usando `kagglehub`. É necessário ter conta no Kaggle e estar autenticado.

**Opção B — Manual:**
1. Acesse: https://www.kaggle.com/datasets/mexwell/autoscout-data
2. Baixe o arquivo `autoscout.csv`
3. Coloque na pasta `data/`

### 5. Executar o Notebook

```bash
jupyter notebook notebooks/analise_completa.ipynb
```

Execute todas as células em ordem (Cell > Run All).

### 6. Gerar o Relatório em PDF

Após executar o notebook (que gera as figuras na pasta `figures/`):

```bash
python gerar_relatorio.py
```

O PDF será gerado em `relatorio/relatorio_tecnico.pdf`.

## Tecnologias e Bibliotecas

- **Python 3.10 a 3.13** recomendado para compatibilidade com o `requirements.txt`
- **pandas** - Manipulação e análise de dados
- **numpy** - Computação numérica
- **matplotlib** - Visualização de dados
- **seaborn** - Visualização estatística
- **scikit-learn** - Modelos de aprendizado de máquina
- **fpdf2** - Geração de relatório em PDF
- **kagglehub** - Download do dataset do Kaggle
- **jupyter** - Ambiente de notebooks interativos

## Dataset

- **Nome:** AutoScout Data
- **Fonte:** Kaggle (por mexwell)
- **Link:** https://www.kaggle.com/datasets/mexwell/autoscout-data
- **Registros:** ~15.915
- **Variáveis:** 23 (incluindo a variável alvo `price`)
- **Tipo de Problema:** Regressão

## Referências

1. mexwell (2023). AutoScout Data. Kaggle. https://www.kaggle.com/datasets/mexwell/autoscout-data
2. Pedregosa, F. et al. (2011). Scikit-learn: Machine Learning in Python. JMLR 12, pp. 2825-2830.
3. Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32.
4. Friedman, J.H. (2001). Greedy Function Approximation: A Gradient Boosting Machine. Annals of Statistics, 29(5), 1189-1232.
5. James, G., Witten, D., Hastie, T., & Tibshirani, R. (2013). An Introduction to Statistical Learning. Springer.
