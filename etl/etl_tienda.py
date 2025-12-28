import pandas as pd
import yaml
from sqlalchemy import create_engine
import sys

print("II Iniciando ETL...")

# ---------- Cargar configuración ----------
try:
    print("II Cargando archivo config.yaml...")
    with open("config.yaml") as f:
        config = yaml.safe_load(f)
    print("OK config.yaml cargado correctamente")
except Exception as e:
    print("EE Error cargando config.yaml:", e)
    sys.exit(1)

# ---------- Crear engines SQLAlchemy ----------
def get_engine(db_conf, label):
    print(f"II Conectando a BD {label} ({db_conf['database']})...")
    return create_engine(
        f"mysql+pymysql://{db_conf['user']}:{db_conf['password']}@"
        f"{db_conf['host']}:{db_conf.get('port', 3306)}/{db_conf['database']}"
    )

# ---------- Abrir conexiones ----------
try:
    source_engine = get_engine(config["source_db"], "origen")
    with source_engine.connect():
        print("II Conexión a BD origen OK")
except Exception as e:
    print("EE Error conexión BD origen:", e)
    sys.exit(1)

try:
    target_engine = get_engine(config["target_db"], "destino")
    with target_engine.connect():
        print("II Conexión a BD destino OK")
except Exception as e:
    print("EE Error conexión BD destino:", e)
    sys.exit(1)

# ---------- ETL ----------
tables = ["clientes", "productos", "ventas"]

for table in tables:
    try:
        print(f"II Procesando tabla: {table}")

        df = pd.read_sql(f"SELECT * FROM {table}", source_engine)
        print(f"   → Registros leídos: {len(df)}")

        df.to_sql(
            table,
            target_engine,
            if_exists="replace",
            index=False
        )

        print(f"   OK Tabla {table} cargada correctamente")

    except Exception as e:
        print(f"EE Error procesando tabla {table}: {e}")

print(" OK ETL ejecutado correctamente")
