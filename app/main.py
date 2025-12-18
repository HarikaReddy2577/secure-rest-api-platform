from fastapi import FastAPI
from app.api.routes import auth, users
from app.database.session import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Secure REST API Platform")

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Secure REST API Platform is running"}
