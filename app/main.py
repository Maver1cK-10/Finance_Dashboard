from fastapi import FastAPI

from app.api.routes import user
from app.db.database import Base, engine
from app.models import user as user_model

app = FastAPI()

# ✅ Create tables
Base.metadata.create_all(bind=engine)

# ✅ Include routes
app.include_router(user.router, prefix="/users", tags=["Users"])