

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3c12135c2b644c25bd62c6706eb311d5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI0NDE0NTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNhZGJlLTMxMDEtN2IxZi05YTY2LTI0NzIxZGExZmMzMCJdfSwicnciOnsibnMiOlsiMDE5Y2FkYmUtMzEwMS03YjFmLTlhNjYtMjQ3MjFkYTFmYzMwIl19fSwicmlkIjoiNDI1Y2YzNGYtOTk2Yi00ZmQ4LTg4MmItMmM4NzZlYzE3ZjEwIn0.3hZNrhxjE_LBhvmX0SQ4_ZDepCkx1M-vdkZXX2FJUyrrY9Sk6caXAYlLVVOeJf4JqhxMQKbcL-LimpiScycRDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

