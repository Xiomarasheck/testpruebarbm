import osfrom dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

load_dotenv()

def obtener_conexion():
    url = os.getenv("URL_BASE_DATOS")
    if not url:
        raise RuntimeError("Falta URL_BASE_DATOS en .env")
    return psycopg2.connect(url, cursor_factory=RealDictCursor)

def migrar():
    conexion = obtener_conexion()
    cursor = conexion.cursos()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS params (
                   id SERIAL PRIMARY KEY,
                   name TEXT UNIQUE NOT NULL,
                   "values" JSONB NOT NULL,
                   created_at TIMESTAMP DEFAULT NOW()
                   updated_at TIMESTAMP DEFAULT NOW()
                   );

    """)
    conexion.commit()
    cursor.close()
    conexion.close()