from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import auth, users

app = FastAPI(title="Auth Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.include_router(auth.router)
app.include_router(users.router)


@app.get("/health")
def health():
    return {"status": "ok"}
