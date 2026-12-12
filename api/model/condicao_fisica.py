from sqlalchemy import Column, String, Integer, DateTime, Float, Enum as SQLEnum
from enum import Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union, Optional
from  model import Base

class Genero(Enum):
    MALE = "Male"
    FEMALE = "Female"

class categoriaBinaria(Enum):
    YES = "yes"
    NO = "no"

class CategoriaFrequencia(Enum):
    SOMETIMES = "Sometimes"
    ALWAYS = "Always"
    FREQUENTLY = "Frequently"
    NEVER = "no"

class TipoTransporte(Enum):
    PUBLIC_TRANSPORTATION = "Public_Transportation"
    WALKING = "Walking"
    AUTOMOBILE = "Automobile"
    MOTORBIKE = "Motorbike"
    BIKE = "Bike"

class NivelObesidade(Enum):
    INSUFFICIENT_WEIGHT = "Insufficient Weight"
    NORMAL_WEIGHT = "Normal Weight"
    OVERWEIGHT_LEVEL_I = "Overweight Level I"
    OVERWEIGHT_LEVEL_II = "Overweight Level II"
    OBESITY_TYPE_I = "Obesity Type I"
    OBESITY_TYPE_II = "Obesity Type II"
    OBESITY_TYPE_III = "Obesity Type III"

class CondicaoFisica(Base):
    __tablename__ = 'condicao_fisica'

    id = Column("pk_condicao_fisica", Integer, primary_key=True)
    gender = Column(
        SQLEnum(Genero, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    age = Column(Integer, default = None)
    height = Column(Float,  default = None) 
    weight = Column(Float,  default = None)
    familyObesity = Column(
        SQLEnum(categoriaBinaria, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    favc = Column(
        SQLEnum(categoriaBinaria, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    fcvc = Column(Integer, default = None)
    ncp =  Column(Float,  default = None)
    caec = Column(
        SQLEnum(CategoriaFrequencia, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    smoke =  Column(
        SQLEnum(categoriaBinaria, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    ch2o = Column(Float,  default = None)
    scc = Column(
        SQLEnum(categoriaBinaria, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    faf = Column(Float,  default = None)
    tue = Column(Integer, default = None)
    calc = Column(
        SQLEnum(CategoriaFrequencia, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
    
    mtrans = Column(
        SQLEnum(TipoTransporte, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
 
    ObesityLevel = Column(
        SQLEnum(NivelObesidade, values_callable=lambda enum_cls: [item.value for item in enum_cls]),
        nullable=False,
    )
 
    def __init__(self, gender:Genero, age:Optional[int], height:float, weight:float, familyObesity:categoriaBinaria, favc:categoriaBinaria, fcvc:Integer, ncp:Float, caec:CategoriaFrequencia, smoke:categoriaBinaria, ch2o:Float, scc:categoriaBinaria, faf:Float, tue:Integer, calc:CategoriaFrequencia, mtrans:TipoTransporte, ObesityLevel:Optional[NivelObesidade] = None):
        """
        Cria uma Condição Física

        Arguments:
            gender: gênero da pessoa.
            age: idade da pessoa.
            height: altura da pessoa.
            weight: peso da pessoa.
            familyObesity: histórico familiar de obesidade. (yes/no)
            favc: consumo de alimentos com alto teor calórico. (yes/no)
            fcvc: consumo de vegetais nas refeições. (quantidade)
            ncp: número de refeições por dia. (quantidade)
            caec: come entre as refeições. (categoria frequência)
            smoke: hábito de fumar. (yes/no)
            ch2o: consumo de água. (quantidade)
            scc: monitora o consumo de calorias. (yes/no)
            faf: frequência de atividade física. (quantidade)
            tue: tempo de uso de eletrônicos. (quantidade)
            calc: frequencia que bebe bebidas alcoólicas. (categoria frequência)
            mtrans: meio de transporte que costuma utilizar. (tipo transporte)
            ObesityLevel: nível de obesidade.
        """
        self.gender = gender
        self.age = age
        self.height = height
        self.weight = weight
        self.familyObesity = familyObesity
        self.favc = favc
        self.fcvc = fcvc
        self.ncp = ncp
        self.caec = caec
        self.smoke = smoke
        self.ch2o = ch2o
        self.scc = scc
        self.faf = faf
        self.tue = tue
        self.calc = calc
        self.mtrans = mtrans
        self.ObesityLevel = ObesityLevel
       
        

