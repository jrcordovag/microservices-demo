from flask import Flask, request, jsonify
import psycopg2, os

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "productos_db")
DB_NAME = os.getenv("DB_HOST", "productos_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

def get_conn():
    return psycopg2.connect(host=DB_HOST,database=DB_NAME,user=DB_USER,password=DB_PASS)

@app.route("/productos",methods=["GET"])
def listar():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT id, nombre FROM productos;")
    rows = cur.fetchall()
    cur.close(); conn.close()
    return jsonify([{"id": r[0], "nombre": r[1]} for r in rows])

@app.route("/productos",methods=["POST"])
def crear():
    data = request.json
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO productos (nombre) VALUES (%s) RETURNING id;", (data["nombre"],))
    new_id = cur.fetchone()[0]
    conn.commit(); cur.close(); conn.close()
    return jsonify({"id" : new_id, "nombre": data["nombre"]}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
