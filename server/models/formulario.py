from sqlalchemy import Column,String,Boolean,Integer,ForeignKey
from sqlalchemy.orm import relationship
from server.configs.database import Base

class Formulario(Base):
    __tablename__="FORMULARIO"

    idFormulario=Column(Integer,primary_key=True,index=True)
    titulo=Column(String,nullable=False)
    descripcion=Column(String,nullable=True)
    tipoFormulario=Column(Boolean,nullable=False,index=True)#True:Público/False: Privado
    vig_formulario=Column(Boolean,nullable=False,default=True)
    idCategoria=Column(Integer,ForeignKey("CATEGORIA.idCategoria"),nullable=False)
    idUsuario=Column(Integer,ForeignKey("USUARIO.idUsuario"))

    usuarios=relationship("Usuario",back_populates="formularios_creados")
    formularios_asignados=relationship("FormularioSala",back_populates="formulario")
    preguntas=relationship("Pregunta",back_populates="formulario")
    categoria_asignada=relationship("Categoria",back_populates="categoria_asignada")