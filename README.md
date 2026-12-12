# API ChecarObesidade

**API REST** em Python (Flask) que recebe dados de hábitos e condição física de uma pessoa, classifica o **nível de obesidade** com um modelo de Machine Learning e persiste o resultado em banco SQLite. Faz parte do material da disciplina **Desenvolvimento Full Stack Básico**.

O front-end (pasta [../front_end](../front_end)) consome esta API.

---

## Estrutura

```
api/
├── app.py                         # Rotas da API
├── model/                         # Modelos SQLAlchemy (CondicaoFisica, Meta)
├── schemas/                       # Schemas Pydantic (entrada/saída)
├── MachineLearning/
│   ├── modelo/pipeline_nivel_obesidade.pkl   # Pipeline treinado
│   ├── X_test_dataset_obesidade.csv          # Dados de teste (features)
│   └── y_test_dataset_obesidade.csv          # Dados de teste (rótulos)
├── database/db.sqlite3            # Banco (criado automaticamente)
├── teste_modelo.py                # Teste automatizado do modelo (pytest)
└── requirements.txt
```

---

## Como subir a API localmente

Requisito: **Python 3.11** (o `scikit-learn==1.6.1` do modelo não possui build para o Python 3.14).

Execute a partir da pasta `api`:

```powershell
# 1. Criar o ambiente virtual
py -3.11 -m venv venv

# 2. Ativar (se bloqueado: Set-ExecutionPolicy -Scope Process Bypass)
.\venv\Scripts\Activate.ps1

# 3. Instalar dependências
pip install -r requirements.txt pytest

# 4. Subir a API
flask run --host 0.0.0.0 --port 5000 --reload
```


> O modelo é carregado por caminho relativo (`./MachineLearning/...`); execute sempre a partir da pasta `api`.

Para desativar o ambiente ao finalizar: `deactivate`.

Documentação interativa (Swagger/Redoc/RapiDoc): [http://localhost:5000](http://localhost:5000) (redireciona para `/openapi`).

---

## Endpoints

### Condição física (classificação de obesidade)

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/condicao_fisica` | Cadastra uma condição física, classifica o nível de obesidade com o modelo e salva (form data) |
| `GET` | `/condicoes_fisicas` | Lista todas as condições físicas cadastradas |
| `GET` | `/condicao_fisica?id=` | Busca uma condição física pelo `id` |
| `DELETE` | `/condicao_fisica?id=` | Remove uma condição física pelo `id` |

Respostas: `200` sucesso, `400` erro ao salvar, `404` não encontrado, `409` duplicidade, `500` falha na classificação.

**Campos do `POST /condicao_fisica`:**

| Campo | Descrição | Valores |
|-------|-----------|---------|
| `gender` | Gênero | `Male`, `Female` |
| `age` | Idade | inteiro |
| `height` | Altura (m) | float > 0 |
| `weight` | Peso (kg) | float > 0 |
| `familyObesity` | Histórico familiar de sobrepeso | `yes`, `no` |
| `favc` | Consome alimentos muito calóricos | `yes`, `no` |
| `fcvc` | Frequência de vegetais nas refeições | inteiro |
| `ncp` | Nº de refeições principais por dia | float |
| `caec` | Come entre as refeições | `no`, `Sometimes`, `Frequently`, `Always` |
| `smoke` | Fumante | `yes`, `no` |
| `ch2o` | Consumo diário de água | float |
| `scc` | Monitora calorias | `yes`, `no` |
| `faf` | Frequência de atividade física | float |
| `tue` | Tempo de uso de eletrônicos | inteiro |
| `calc` | Consumo de álcool | `no`, `Sometimes`, `Frequently`, `Always` |
| `mtrans` | Meio de transporte | `Public_Transportation`, `Walking`, `Automobile`, `Motorbike`, `Bike` |

A resposta inclui todos os campos mais `ObesityLevel` (nível previsto pelo modelo).


### Documentação

| Método | Rota | Descrição |
|--------|------|-----------|
| `GET` | `/` | Redireciona para `/openapi` |

---

## Funcionalidades do front-end

Interface estática (HTML/CSS/JS) em [../front_end](../front_end), sem build. Abra `front_end/index.html` no navegador com a API rodando em `http://127.0.0.1:5000`.

- **Formulário de cadastro** com os dados pessoais e de hábitos (gênero, idade, altura, peso, histórico familiar, alimentação, água, álcool, fumo, atividade física, eletrônicos, transporte).
- **Classificação automática**: ao enviar, a API retorna o nível de obesidade, exibido na tabela.
- **Listagem** de todas as condições físicas já cadastradas, carregada ao abrir a página (`GET /condicoes_fisicas`).
- **Exclusão** de um registro pelo botão "×" da linha, com confirmação (`DELETE /condicao_fisica`).

---

## Modelo de Machine Learning

- **Algoritmo:** árvore de decisão **CART** (`DecisionTreeClassifier`, `criterion='entropy'`, `max_depth=8`).
- **Pipeline** (scikit-learn 1.6.1), salvo em `MachineLearning/modelo/pipeline_nivel_obesidade.pkl`:
  1. `ColumnTransformer`:
     - numéricas (`Age`, `Height`, `Weight`, `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE`) → `MinMaxScaler`
     - categóricas (`Gender`, `family_history_with_overweight`, `FAVC`, `CAEC`, `SMOKE`, `SCC`, `CALC`, `MTRANS`) → `OneHotEncoder(handle_unknown='ignore')`
  2. `DecisionTreeClassifier`.
- **Classes previstas** (`ObesityLevel`): `Insufficient_Weight`, `Normal_Weight`, `Overweight_Level_I`, `Overweight_Level_II`, `Obesity_Type_I`, `Obesity_Type_II`, `Obesity_Type_III`.
- **Entrada:** DataFrame com as 16 colunas acima, na ordem de `feature_names_in_` do pipeline.

---

## Testes (pytest)

O arquivo `teste_modelo.py` carrega o pipeline e avalia a **acurácia** no conjunto de teste (`X_test_dataset_obesidade.csv` / `y_test_dataset_obesidade.csv`), exigindo **acurácia ≥ 0.78**. Recall, precisão e F1 estão disponíveis comentados no arquivo.

Com o ambiente virtual ativo, a partir da pasta `api`:

```powershell
pytest -v teste_modelo.py
```

Resultado esperado: `1 passed`.

Observações:
- Rode o pytest **dentro do venv Python 3.11**; no Python 3.14 global faltam `pandas`/`scikit-learn` compatíveis.
- Rode a partir da pasta `api`, pois os caminhos dos arquivos são relativos.
- O `.pkl` foi gerado com scikit-learn 1.6.1; outra versão pode falhar ao carregar o modelo.
