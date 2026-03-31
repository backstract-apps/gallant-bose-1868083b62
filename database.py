

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-bc63e0842d15416a9f71d9403538a62a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5MzcyNjQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MjgxLTQwMDEtNzZlZC1hMTI4LWQ3OTYzYWU3OWRlZiJdfSwicnciOnsibnMiOlsiMDE5ZDQyODEtNDAwMS03NmVkLWExMjgtZDc5NjNhZTc5ZGVmIl19fSwicmlkIjoiYWE2MjFmNDktNzZmYi00ZjhkLWE0ODktYzBiM2NiZWYxYWI0In0.UGQaJJVyc0pRaWo6SNzADNzs0_Ov4QXAS39TM8N_9kbsuq7gd1FF_MjZcIMG4pxaYN3pffYL9T77z3V2XyKzCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

