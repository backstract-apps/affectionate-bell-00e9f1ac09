

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0d7501cd6d844affad38eb94f014c466-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAyMDM4NTYsInAiOnsicm9hIjp7Im5zIjpbImQ5N2U1YmM3LTRhOTktNDhkOS05MjIzLWZhNmE3ZDExMGVhZCJdfSwicnciOnsibnMiOlsiZDk3ZTViYzctNGE5OS00OGQ5LTkyMjMtZmE2YTdkMTEwZWFkIl19fSwicmlkIjoiYmNiMGU3NTUtNGJjNi00NTUxLWJmODMtMmU5NWQ5YmJkMTFkIn0.wtRKFmlkFl2nWa4jhkePE5nvVKbES1TIPuGEGxSVENOl5pLY-06U3FGMJU9kW8PY033fLWt0rOvSpv7dRDosBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

