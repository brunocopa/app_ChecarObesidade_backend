from sqlalchemy import Column, String, Integer, DateTime, Float, Enum as SQLEnum
from enum import Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union, Optional

from  model import Base


# STATUS DE ANDAMENTO DAS METAS
class StatusMeta(Enum):
    NAO_INICIADA = "Não Iniciada"
    EM_ANDAMENTO = "Em Andamento"
    CONCLUIDA = "Concluída"
    CANCELADA = "Cancelada"
    ESPERANDO = "Esperando"

class Meta(Base):
    __tablename__ = 'meta'

    id = Column("pk_meta", Integer, primary_key=True)
    codigo = Column(String(20), unique=True)
    descricao = Column(String(200))
    criterio_aceite = Column(String(200))
    observacoes = Column(String(200), default = None)
    prazo = Column(String(20), default = None)
    status = Column(SQLEnum(StatusMeta), default=StatusMeta.NAO_INICIADA)
    ano = Column(Integer, default = datetime.now().year)
 

 
    def __init__(self, codigo:str, descricao:str, criterio_aceite:str, prazo:Optional[str], status:StatusMeta, ano:Optional[int], observacoes:Optional[str]):
        """
        Cria uma Meta

        Arguments:
            codigo: código da meta. 
            descricao: descrição da meta.
            criterio_aceite: critério de aceite da meta.
            prazo: prazo para atingir a meta.
            status: status da meta.
            ano: ano da meta.
            observacoes: observações do andamento da meta.
        """
        self.codigo = codigo
        self.descricao = descricao
        self.criterio_aceite = criterio_aceite
        self.prazo = prazo
        self.status = status
        self.observacoes = observacoes

        # se ano não for informado, será o ano atual
        self.ano = ano if ano else datetime.now().year

        

