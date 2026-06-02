from datetime import datetime
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import sqlite3

app = FastAPI(title="IsyShell API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TOKEN_VALIDO = "12345"

def verificar_token(x_isy_token):
    if x_isy_token != TOKEN_VALIDO:
        raise HTTPException(status_code=401, detail="Token inválido ou ausente")

def salvar_log(script, status):
    conexao = sqlite3.connect("logs.db")
    cursor = conexao.cursor()

    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    cursor.execute(
        "INSERT INTO logs (script, status, data_hora) VALUES (?, ?, ?)",
        (script, status, data_hora)
    )

    conexao.commit()
    conexao.close()

@app.get("/")
def home():
    return {"mensagem": "API IsyShell funcionando"}

@app.post("/executar/cleanup")
def executar_cleanup(x_isy_token: str = Header(None)):
    verificar_token(x_isy_token)

    resultado = subprocess.run(
        ["cmd", "/c", "echo Limpeza de logs executada com sucesso!"],
        capture_output=True,
        text=True
    )

    status = "sucesso" if resultado.returncode == 0 else "erro"
    salvar_log("cleanup_logs", status)

    return {
        "script": "cleanup_logs",
        "status": status,
        "saida": resultado.stdout,
        "erro": resultado.stderr
    }

@app.post("/executar/disco")
def executar_disco(x_isy_token: str = Header(None)):
    verificar_token(x_isy_token)

    resultado = subprocess.run(
        ["cmd", "/c", "echo Verificacao de disco concluida com sucesso!"],
        capture_output=True,
        text=True
    )

    status = "sucesso" if resultado.returncode == 0 else "erro"
    salvar_log("verificar_disco", status)

    return {
        "script": "verificar_disco",
        "status": status,
        "saida": resultado.stdout,
        "erro": resultado.stderr
    }

@app.post("/executar/backup")
def executar_backup(x_isy_token: str = Header(None)):
    verificar_token(x_isy_token)

    resultado = subprocess.run(
        ["cmd", "/c", "echo Backup simulado executado com sucesso!"],
        capture_output=True,
        text=True
    )

    status = "sucesso" if resultado.returncode == 0 else "erro"
    salvar_log("backup_sistema", status)

    return {
        "script": "backup_sistema",
        "status": status,
        "saida": resultado.stdout,
        "erro": resultado.stderr
    }

@app.get("/logs")
def listar_logs():
    conexao = sqlite3.connect("logs.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT id, script, status, data_hora FROM logs")
    dados = cursor.fetchall()

    conexao.close()

    return {
        "logs": dados
    }