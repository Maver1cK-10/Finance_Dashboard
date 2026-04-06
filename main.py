from fastapi import FastAPI
from app.db.database import engine, Base
from app.api.routes import user, auth, transaction, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Dashboard API",
    description="Backend for a role-based finance dashboard system",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(transaction.router)
app.include_router(dashboard.router)


@app.get("/")
def root():
    return {"message": "Finance Dashboard API is running"}