import pymysql

print("Probando conexión con PyMySQL...")

try:
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="nueva_clave",
        database="tienda",
        port=3306,
        connect_timeout=3
    )
    print("✅ Conexión OK con PyMySQL")
    conn.close()
except Exception as e:
    print("❌ Error:", e)
