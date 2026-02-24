from pydantic import BaseModel, EmailStr, Field
from datetime import date

class UsuarioBase(BaseModel):
    alias:str
    email:EmailStr

class UsuarioCreate(UsuarioBase):
    clave:str=Field(..., min_length=20)

class UsuarioUpdate(BaseModel):
    alias:str|None=None
    email:EmailStr|None=None
    clave:str|None=None

class UsuarioResponse(UsuarioBase):
    idUsuario:int
    vig_usuario:bool

    class Config:
        from_attributes = True

class PersonaBase(BaseModel):
    nombPersona:str
    apePaterno:str
    apeMaterno:str
    numDocumento: str = Field(..., min_length=8, max_length=20)
    idDocumento:int

class PersonaCreate(PersonaBase):
    sexo:bool
    f_nacimiento:date
    direccion:str
    idUsuario:int

class PersonaUpdate(BaseModel):
    nombPersona:str|None=None
    apePaterno:str|None=None
    apeMaterno:str|None=None
    f_nacimiento:date|None=None
    direccion:str|None=None

class PersonaResponse(BaseModel):
    idPersona:int
    vig_persona:bool
    idDocumento:int
    
    class Config:
        from_attributes = True

class InvitadoBase(BaseModel):
    vig_invitado:bool

class InvitadoCreate(InvitadoBase):
    nombInvitado:str

class InvitadoUpdate(BaseModel):
    nombInvitado:str|None=None
    vig_invitado:bool|None=None

class InvitadoResponse(BaseModel):
    idInvitado:int
    vig_invitado:bool

    class Config:
        from_attributes=True

class DocumentoBase(BaseModel):
    vig_documento:bool

class DocumentoCreate(DocumentoBase):
    nombDocumento:str
    vig_documento:bool

class DocumentoUpdate(BaseModel):
    nombDocumento:str| None=None
    vig_documento:bool| None=None

class DocumentoResponse(BaseModel):
    idDocumento:int
    vig_documento:bool
    class Config:
        from_attributes=True