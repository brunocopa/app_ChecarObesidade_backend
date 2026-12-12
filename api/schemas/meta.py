from pydantic import BaseModel
from typing import Optional, List
from model.meta import Meta, StatusMeta
from datetime import datetime



class MetaSchema(BaseModel):
    """ Define como uma nova meta a ser inserida deve ser representada
    """
    codigo: str = "NEG-001"
    descricao: str = "Descrição da meta"
    criterio_aceite: str = "Critério de aceite"
    prazo: Optional[str] = None
    status: StatusMeta = StatusMeta.NAO_INICIADA
    ano: int = datetime.now().year
    observacoes: Optional[str] = None


class MetaBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita apenas com base no código da meta.
    """
    codigo: str = "NEG-001"


class ListagemMetasSchema(BaseModel):
    """ Define como uma listagem de metas será retornada.
    """
    metas:List[MetaSchema]


def apresenta_metas(metas: List[Meta]):
    """ Retorna uma representação da meta seguindo o schema definido em
        MetaViewSchema.
    """
    result = []
    for meta in metas:
        result.append({
            "codigo": meta.codigo,
            "descricao": meta.descricao,
            "criterio_aceite": meta.criterio_aceite,
            "prazo": meta.prazo,
            "status": meta.status.value,
            "ano": meta.ano,
            "observacoes": meta.observacoes
        })

    return {"metas": result}


class MetaViewSchema(BaseModel):
    """ Define como uma meta será retornada: meta.
    """
    id: int = 1
    codigo: str = "NEG-001"
    descricao: str = "Descrição da meta"
    criterio_aceite: str = "Critério de aceite"
    prazo: Optional[str] = None
    status: StatusMeta = StatusMeta.NAO_INICIADA
    ano: Optional[int] = 2026
    observacoes: Optional[str] = None
   


class MetaUpdateSchema(BaseModel):
    """ Define os campos que podem ser atualizados em uma meta.
        O código é obrigatório para identificar a meta; os demais são opcionais.
    """
    codigo: str = "NEG-001"
    descricao: Optional[str] = None
    criterio_aceite: Optional[str] = None
    prazo: Optional[str] = None
    status: StatusMeta = StatusMeta.NAO_INICIADA
    ano: Optional[int] = None
    observacoes: Optional[str] = None


class MetaDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição
        de remoção.
    """
    mesage: str
    codigo: str

class MetaBuscaAnoSchema(BaseModel):
    """ Define a busca de metas por ano. """
    ano: int = datetime.now().year

def apresenta_meta(meta: Meta):
    """ Retorna uma representação da meta seguindo o schema definido em
        MetaViewSchema.
    """
    return {
        "id": meta.id,
        "codigo": meta.codigo,
        "descricao": meta.descricao,
        "criterio_aceite": meta.criterio_aceite,
        "prazo": meta.prazo,
        "status": meta.status.value,
        "ano": meta.ano,
        "observacoes": meta.observacoes
     
    }
