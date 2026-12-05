from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="API de Información Personal",
    description="API REST que devuelve el nombre y el álbum favorito.",
    version="1.0.1",
)


class PerfilResponse(BaseModel):
    nombre: str
    album_favorito: str
    artista: str


@app.get("/", response_model=PerfilResponse, tags=["Perfil"])
def obtener_informacion():
    return PerfilResponse(
        nombre="Fernando Josúe López Iboy",
        album_favorito="Graduation",
        artista="Kanye West",
    )