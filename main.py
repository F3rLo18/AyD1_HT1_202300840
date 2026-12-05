from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="API de HT1",
    description="API REST que devuelve el nombre y la canción favorita.",
    version="1.0.0",
)


class PerfilResponse(BaseModel):
    nombre: str
    cancion_favorita: str
    artista: str


@app.get("/", response_model=PerfilResponse, tags=["Perfil"])
def obtener_informacion():
    return PerfilResponse(
        nombre="Fernando Josúe López Iboy",
        cancion_favorita="Passionfruit",
        artista="Drake",
    )
