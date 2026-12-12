import pickle
from enum import Enum

from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote

from sqlalchemy.exc import IntegrityError

from model import Session, CondicaoFisica
from model.condicao_fisica import NivelObesidade
from logger import logger
from schemas import *
from flask_cors import CORS

from schemas.condicao_fisica import CondicaoFisicaSchema, CondicaoFisicaBuscaSchema, ListagemCondicaoFisicaSchema, CondicaoFisicaViewSchema, CondicaoFisicaUpdateSchema, CondicaoFisicaDelSchema, apresenta_condicaoFisica, apresenta_condicao_fisica

info = Info(title="Minha API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
condicao_fisica_tag = Tag(name="CondicaoFisica", description="Adição, visualização e remoção de condições físicas à base")

@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


# ROTAS DE CONDIÇÕES FÍSICAS
@app.post('/condicao_fisica', tags=[condicao_fisica_tag],
          responses={"200": CondicaoFisicaViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_condicao_fisica(form: CondicaoFisicaSchema):
    """Adiciona uma nova Condição Física à base de dados 

    Retorna uma representação das condições físicas e classificação de obesidade.
    """
    condicao = CondicaoFisica(
        gender=form.gender,
        age=form.age,
        height=form.height,
        weight=form.weight,
        familyObesity=form.familyObesity,
        favc=form.favc,
        fcvc=form.fcvc,
        ncp=form.ncp,
        caec=form.caec,
        smoke=form.smoke,
        ch2o=form.ch2o,
        scc=form.scc,
        faf=form.faf,
        tue=form.tue,
        calc=form.calc,
        mtrans=form.mtrans)

    # Carregando o modelo de classificação de obesidade
    
    pipeline_path = "./MachineLearning/modelo/pipeline_nivel_obesidade.pkl"

    # Realizando a predição do nível de obesidade (enums enviados como texto)
    def valor(campo):
        return campo.value if isinstance(campo, Enum) else campo

    condicao_features = [valor(campo) for campo in (
        condicao.gender,
        condicao.age,
        condicao.height,
        condicao.weight,
        condicao.familyObesity,
        condicao.favc,
        condicao.fcvc,
        condicao.ncp,
        condicao.caec,
        condicao.smoke,
        condicao.ch2o,
        condicao.scc,
        condicao.faf,
        condicao.tue,
        condicao.calc,
        condicao.mtrans
    )]
    try:
        with open(pipeline_path, "rb") as file:
            pipeline = pickle.load(file)

        # o pipeline foi treinado com DataFrame; usa os nomes de coluna do treino
        import pandas as pd
        colunas = getattr(pipeline, "feature_names_in_", None)
        entrada = pd.DataFrame([condicao_features], columns=colunas)
        condicao.ObesityLevel = NivelObesidade(str(pipeline.predict(entrada)[0]).replace("_", " "))
    except Exception as e:
        
        error_msg = f"Não foi possível classificar o nível de obesidade: {e}"
        logger.exception(error_msg)
        return {"mesage": error_msg}, 500
    
    logger.debug(f"Adicionando condição física de gender: '{condicao.gender}'")
    try:
        # criando conexão com a base
        session = Session()
        # adicionando condição física
        session.add(condicao)
        # efetivando o camando de adição de novo item na tabela
        session.commit()
        logger.debug(f"Adicionado condição física de gender: '{condicao.gender}'")
        return apresenta_condicao_fisica(condicao), 200

    except IntegrityError as e:
        # como a duplicidade do código é a provável razão do IntegrityError
        error_msg = "Condição física de mesmo gender já salva na base :/"
        logger.warning(f"Erro ao adicionar condição física '{condicao.gender}', {error_msg}")
        return {"mesage": error_msg}, 409

    except Exception as e:
        # caso um erro fora do previsto
        error_msg = "Não foi possível salvar novo item :/"
        logger.warning(f"Erro ao adicionar condição física '{condicao.gender}', {error_msg}")
        return {"mesage": error_msg}, 400


@app.delete('/condicao_fisica', tags=[condicao_fisica_tag],
            responses={"200": CondicaoFisicaDelSchema, "404": ErrorSchema})
def del_condicao_fisica(query: CondicaoFisicaBuscaSchema):
    """Deleta uma Condição Física a partir do id informado

    Retorna uma mensagem de confirmação da remoção.
    """
    condicao_id = unquote(unquote(str(query.id)))
    print(condicao_id)
    logger.debug(f"Deletando dados sobre condição física #{condicao_id}")
    # criando conexão com a base
    session = Session()
    # fazendo a remoção
    count = session.query(CondicaoFisica).filter(CondicaoFisica.id == condicao_id).delete()
    session.commit()

    if count:
        # retorna a representação da mensagem de confirmação
        logger.debug(f"Deletado condição física #{condicao_id}")
        return {"mesage": "Condição física removida", "id": condicao_id}
    else:
        # se a condição física não foi encontrada
        error_msg = "Condição física não encontrada na base :/"
        logger.warning(f"Erro ao deletar condição física #'{condicao_id}', {error_msg}")
        return {"mesage": error_msg}, 404

@app.get('/condicoes_fisicas', tags=[condicao_fisica_tag],
         responses={"200": ListagemCondicaoFisicaSchema, "404": ErrorSchema})
def get_condicoes_fisicas():
    """Faz a busca por todas as Condições Físicas cadastradas

    Retorna uma representação da listagem de condições físicas.
    """
    logger.debug(f"Coletando condições físicas ")
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    condicoes = session.query(CondicaoFisica).all()

    if not condicoes:
        # se não há condições físicas cadastradas
        return {"condicoes_fisicas": []}, 200
    else:
        logger.debug(f"%d condições físicas econtradas" % len(condicoes))
        # retorna a representação de condição física
        print(condicoes)
        return {"condicoes_fisicas": [apresenta_condicao_fisica(c) for c in condicoes]}, 200


@app.get('/condicao_fisica', tags=[condicao_fisica_tag],
         responses={"200": CondicaoFisicaViewSchema, "404": ErrorSchema})
def get_condicao_fisica(query: CondicaoFisicaBuscaSchema):
    """Faz a busca por uma Condição Física a partir do id informado

    Retorna uma representação da condição física.
    """
    condicao_id = query.id
    logger.debug(f"Coletando dados sobre condição física #{condicao_id}")
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    condicao = session.query(CondicaoFisica).filter(CondicaoFisica.id == condicao_id).first()

    if not condicao:
        # se a condição física não foi encontrada
        error_msg = "Condição física não encontrada na base :/"
        logger.warning(f"Erro ao buscar condição física '{condicao_id}', {error_msg}")
        return {"mesage": error_msg}, 404
    else:
        logger.debug(f"Condição física econtrada: '{condicao.id}'")
        # retorna a representação de condição física
        return apresenta_condicao_fisica(condicao), 200




