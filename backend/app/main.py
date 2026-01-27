from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.enhance import router as enhance_router


app = FastAPI(title="LumiFix API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(enhance_router,prefix="/api")


app.get("/")
def health():
    return {"status": "LumiFix backend running"}