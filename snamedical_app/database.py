# File: database.py
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

# Menggunakan URL.create agar karakter '#' pada password aman terbaca
url_koneksi = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="rahasiabanget#1",
    host="localhost",
    port=3306,
    database="sanamedical_db"
)

engine = create_engine(url_koneksi, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()