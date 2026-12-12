from model import *
import pandas as pd
import pickle
from sklearn.metrics import accuracy_score, recall_score, precision_score, f1_score

# To run: pytest -v teste_modelo.py


# Parâmetros    
url_dados_X = "./MachineLearning/X_test_dataset_obesidade.csv"
url_dados_y = "./MachineLearning/y_test_dataset_obesidade.csv"
pipeline_path = './MachineLearning/modelo/pipeline_nivel_obesidade.pkl'
colunas = ['idade', 'sexo', 'peso', 'altura', 'circunferencia_cintura', 'circunferencia_quadril', 'class']

# Carga dos dados de teste
dataset_X = pd.read_csv(url_dados_X, delimiter=',')
dataset_y = pd.read_csv(url_dados_y, delimiter=',')

X = dataset_X
y = dataset_y.values.ravel()

    
# Método para testar o modelo de CART (arvode de decisão)
# O nome do método a ser testado necessita começar com "test_"
def test_modelo_cartNivelObesidade():  
    # Importando o modelo de CART (árvore de decisão)
    with open(pipeline_path, "rb") as file:
         pipeline_cart = pickle.load(file)


    # Obtendo as métricas do modelo de CART

    predicoes = pipeline_cart.predict(X)
    acuracia_cart =accuracy_score(y, predicoes)
   
    
    # Testando as métricas do modelo de CART
  
    assert acuracia_cart >= 0.80



