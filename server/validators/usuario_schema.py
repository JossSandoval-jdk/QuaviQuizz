from pydantic import BaseModel, EmailStr, Field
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
    id:int
    vig_usuario:bool

    class Config:
        from_attributes = True