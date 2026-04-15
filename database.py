

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-6b9fc896a33646c6b38be5a225a10fc3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYyNTAwOTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5MGMxLTYwMDEtN2NmNy05YTJmLWU0ZGUyYTgyODkyMSJdfSwicnciOnsibnMiOlsiMDE5ZDkwYzEtNjAwMS03Y2Y3LTlhMmYtZTRkZTJhODI4OTIxIl19fSwicmlkIjoiN2EyMjEwOWYtMmY1YS00MTZmLWFiN2UtZTc5MmJlMmMxMjg0In0.hXKx9uWqvGXt71tTipR_mZylK8XeUFwqaesWariys_tneOSt-RTqewTDEti_Y56TqAECdO8QHf8LUWR88giHDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

