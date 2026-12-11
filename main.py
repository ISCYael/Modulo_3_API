from fastapi import FastAPI

app = FastAPI(title="API REST Hola Mundo")


@app.get("/")
def leer_raiz():
    return {"mensaje": "Hola mundo, crus asul rarara"}
