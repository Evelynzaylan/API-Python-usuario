from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import mysql.connector

db_config = {
    "host": "localhost",
    "port":"3306",
    "user": "root",
    "password": "P@ssw0rd",
    "database": "userAPI"
}
app = FastAPI()

def get_connection():
    return mysql.connector.connect(**db_config)


class Usuario(BaseModel):
    idUsu: int | None = None
    nomeUsu: str
    cargo: str
    dataNasc: datetime

@app.get("/usuarios")
def listar_usuarios():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    if result:
        return result
    return {"erro": "Nenhum usuário encontrado."}

@app.post("/usuarios")
def criar_usuario(usuario: Usuario):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO usuario (nomeUsu, cargo, dataNasc) VALUES (%s, %s, %s)"
    values = (usuario.nomeUsu, usuario.cargo, usuario.dataNasc)
    cursor.execute(sql, values)
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return {"mensagem": "Usuário inserido com sucesso", "id": new_id}

@app.get ("/usuarios/{idUsuario}")
def buscar_usuario(idUsuario : int):
    conn = get_connection()
    cursor = conn.cursor(dictionary= True)
    cursor.execute ("SELECT * FROM usuario WHERE user idUsuario = %s", (idUsuario))
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    if result:
        return result
    return {"erro": "Usuario não encontrado"}

@app.put("/usuarios/{idUsu}")
def atualizar_usuario(idUsu: int, usuario: Usuario):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "UPDATE usuario SET nomeUsu = %s, cargo = %s, dataNasc = %s WHERE idUsu = %s"
    values = (usuario.nomeUsu, usuario.cargo, usuario.dataNasc, idUsu)
    cursor.execute(sql, values)
    conn.commit()
    cursor.close()
    conn.close()
    return {"mensagem": "Usuário atualizado com sucesso"}

@app.delete("/usuarios")
def excluir_usuario(idUsuario : int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuario WHERE idUsuario = %s", (idUsuario))
    conn.commit()
    cursor.close()
    conn.close()
    return {"mensagem": f"Usuário {idUsuario} excluído com sucesso"}
