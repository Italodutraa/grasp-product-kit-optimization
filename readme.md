# Otimização de Kit de Produtos com GRASP

## Descrição
Projeto em Python desenvolvido para a disciplina de Matemática Computacional que aplica a meta-heurística GRASP para selecionar um conjunto de produtos que maximize a harmonia entre eles, respeitando um limite máximo de custo e uma quantidade fixa de itens, com base em dados fornecidos em uma planilha Excel.

## Funcionalidades
- Leitura de preços e matriz de afinidade a partir de arquivo Excel  
- Geração de solução inicial simples (heurística base)  
- Construção de soluções randomizadas com GRASP  
- Aplicação de busca local para refinamento da solução  
- Comparação entre solução base, construtiva e refinada  
- Exibição de relatório final com custo, harmonia e percentual de melhoria  

## Tecnologias Utilizadas
- Python 3  
- Pandas  
- NumPy  
- OpenPyXL (leitura de arquivos `.xlsx`)  

## Como Executar
1. Instale as dependências:
   ```bash
   pip install pandas numpy openpyxl
2. Certifique-se de que o arquivo `entrada_produtos_natal.xlsx` esteja na raiz do projeto.
3. Execute o programa:
   ```bash
   python main.py