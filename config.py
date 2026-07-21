import os
from urllib.parse import urlparse

class Config:
    SECRET_KEY = "praktikum-flask-2026"
    DEBUG = False
    
    # Otomatis pakai file database SQLite
    DATABASE = os.path.join(os.path.dirname(__file__), 'app.db')
    if DATABASE_URL:
        # Jika berjalan di Vercel (Mengurai URL koneksi otomatis)
        url = urlparse(DATABASE_URL)
        HOST = url.hostname
        PORT = url.port or 5432
        USER = url.username
        PASSWORD = url.password
        DATABASE = url.path.lstrip('/')
    else:
        # Jika berjalan di Laptop (XAMPP Lokal)
        HOST = "localhost"
        PORT = 3306
        USER = "root"
        PASSWORD = ""
        DATABASE = "db_akademik"
        DEBUG = True