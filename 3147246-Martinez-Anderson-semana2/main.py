from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# Modelo de validación
class Usuario(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=50, description="Nombre completo")
    edad: int = Field(..., gt=0, le=120, description="Edad válida (1-120)")
    correo: str = Field(..., pattern=r'^\S+@\S+\.\S+$', description="Correo electrónico válido")

@app.get("/")
def read_root() -> dict:
    return {"message": "¡Hola mundo desde FastAPI!"}

@app.get("/hello/{name}")
def read_name(name: str) -> dict:
    return {"message": f"Hola, {name}. Bienvenido a tu primera API."}

@app.get("/saludo")
def saludo() -> dict:
    return {"saludo": "¡Este es otro endpoint simple!"}

# Nuevo endpoint POST
@app.post("/usuarios/")
def crear_usuario(usuario: Usuario) -> dict:
    return {
        "mensaje": "✅ Usuario creado exitosamente",
        "data": usuario.dict()
    }
