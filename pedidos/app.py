from flask import Flask, request, jsonify
import psycopg2, os, httpx
from pybreaker import CircuitBreaker, CircuitBreakerError

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "pedidos_db")
DB_NAME = os.getenv("DB_HOST", "pedidos_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

PRODUCTOS_URL = os.getenv("PRODUCTOS_URL")
HTTP_TIMEOUT = 3.0

def get_conn():
    return psycopg2.connect(host=DB_HOST,database=DB_NAME,user=DB_USER,password=DB_PASS)

#configuracion del breaker
breaker = CircuitBreaker(fail_max=3,reset_timeout=30)

#consulta de prodcutos
@breaker
def consulta_productos():
    #consumir API de productos usando DNS interno de Docker
    return httpx.get(f"{PRODUCTOS_URL}/productos",timeout=HTTP_TIMEOUT)

@app.route("/pedidos", methods=["POST"])
def crear_pedido():
    data = request.json
    producto_id = data.get("producto_id")

    try:
        #intenta validar producto
        r = consulta_productos()
        productos = r.json()
        #valida existencia del producto
        if any(p["id"] == producto_id for p in productos):
            #inserta en pedidos_db
            conn = get_conn(); cur = conn.cursor()
            cur.execute("INSERT INTO pedidos (producto_id) VALUES (%s) RETURNING id;", (producto_id,))
            new_id = cur.fetchone()[0]
            conn.commit(); cur.close(); conn.close()
            return jsonify({"id": new_id, "producto_id": producto_id}), 201
        else:
            return jsonify({"error": "Producto no existe"}), 404
    except httpx.TimeoutException:
        return jsonify({"error": "Servicio de productos no respondió"}), 504
    except CircuitBreakerError:
        return jsonify({"error": "Servicio de productos no disponible temporalmente"}), 503
        
    except Exception as e:
        return jsonify({"error": {str(e)}}), 500





if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

