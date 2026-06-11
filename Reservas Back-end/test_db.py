from database import engine

try:
    conn = engine.connect()
    print("✅ Conectado correctamente a MySQL")
    conn.close()

except Exception as e:
    print("❌ Error:", e)