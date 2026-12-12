from pydantic import BaseModel, Field
from typing import Optional, List
from model.condicao_fisica import CondicaoFisica, Genero, categoriaBinaria, CategoriaFrequencia, TipoTransporte,NivelObesidade
from datetime import datetime



class CondicaoFisicaSchema(BaseModel):
    """Define os dados necessários para registrar uma condição física."""
    gender: Genero
    age: Optional[int] = None
    height: float = Field(gt=0, description="Altura em metros")
    weight: float = Field(gt=0, description="Peso em kg")
    familyObesity: categoriaBinaria
    favc: categoriaBinaria
    fcvc: Optional[int] = None
    ncp: Optional[float] = None
    caec: CategoriaFrequencia
    smoke: categoriaBinaria
    ch2o: Optional[float] = None
    scc: categoriaBinaria
    faf: Optional[float] = None
    tue: Optional[int] = None
    calc: CategoriaFrequencia
    mtrans: TipoTransporte


class CondicaoFisicaBuscaSchema(BaseModel):
    """Define os dados usados para buscar uma condição física pelo id."""
    id: int


class ListagemCondicaoFisicaSchema(BaseModel):
    """ Define como uma listagem de condições físicas será retornada.
    """
    condicoes_fisicas:List[CondicaoFisicaSchema]


def apresenta_condicaoFisica(condicoes: List[CondicaoFisica]):
    """ Retorna uma representação da condição física seguindo o schema definido em
        CondicaoFisicaSchema.
    """
    result = []
    for condicao in condicoes:
        result.append({
            "id": condicao.id,
            "gender": condicao.gender.value,
            "age": condicao.age,
            "height": condicao.height,
            "weight": condicao.weight,
            "familyObesity": condicao.familyObesity.value,
            "favc": condicao.favc.value,
            "fcvc": condicao.fcvc,
            "ncp": condicao.ncp,
            "caec": condicao.caec.value,
            "smoke": condicao.smoke.value,
            "ch2o": condicao.ch2o,
            "scc": condicao.scc.value,
            "faf": condicao.faf,
            "tue": condicao.tue,
            "calc": condicao.calc.value,
            "mtrans": condicao.mtrans.value,
            "ObesityLevel": condicao.ObesityLevel.value
        })

    return {"condicoes_fisicas": result}


class CondicaoFisicaViewSchema(BaseModel):
    """Define como uma condição física será retornada."""
    id: int
    gender: Genero
    age: Optional[int] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    familyObesity: categoriaBinaria
    favc: categoriaBinaria
    fcvc: Optional[int] = None
    ncp: Optional[float] = None
    caec: CategoriaFrequencia
    smoke: categoriaBinaria
    ch2o: Optional[float] = None
    scc: categoriaBinaria
    faf: Optional[float] = None
    tue: Optional[int] = None
    calc: CategoriaFrequencia
    mtrans: TipoTransporte
    ObesityLevel: NivelObesidade


class CondicaoFisicaUpdateSchema(BaseModel):
    """Define os campos atualizáveis de uma condição física, identificada pelo id."""
    id: int
    gender: Optional[Genero] = None
    age: Optional[int] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    familyObesity: Optional[categoriaBinaria] = None
    favc: Optional[categoriaBinaria] = None
    fcvc: Optional[int] = None
    ncp: Optional[float] = None
    caec: Optional[CategoriaFrequencia] = None
    smoke: Optional[categoriaBinaria] = None
    ch2o: Optional[float] = None
    scc: Optional[categoriaBinaria] = None
    faf: Optional[float] = None
    tue: Optional[int] = None
    calc: Optional[CategoriaFrequencia] = None
    mtrans: Optional[TipoTransporte] = None
    ObesityLevel: Optional[NivelObesidade] = None


class CondicaoFisicaDelSchema(BaseModel):
    """Define a estrutura da resposta após a remoção de uma condição física."""
    mensagem: str
    id: int


def apresenta_condicao_fisica(condicao: CondicaoFisica):
    """Retorna uma condição física no formato definido em CondicaoFisicaViewSchema."""
    return {
        "id": condicao.id,
        "gender": condicao.gender.value,
        "age": condicao.age,
        "height": condicao.height,
        "weight": condicao.weight,
        "familyObesity": condicao.familyObesity.value,
        "favc": condicao.favc.value,
        "fcvc": condicao.fcvc,
        "ncp": condicao.ncp,
        "caec": condicao.caec.value,
        "smoke": condicao.smoke.value,
        "ch2o": condicao.ch2o,
        "scc": condicao.scc.value,
        "faf": condicao.faf,
        "tue": condicao.tue,
        "calc": condicao.calc.value,
        "mtrans": condicao.mtrans.value,
        "ObesityLevel": condicao.ObesityLevel.value,
    }
