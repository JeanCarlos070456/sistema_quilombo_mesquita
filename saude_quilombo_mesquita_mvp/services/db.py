import os, sqlite3
from typing import Optional, Dict, Any, List

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, 'data', 'app.db')

def get_conn():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute('PRAGMA journal_mode=WAL;')
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS declaracoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        comunidade TEXT,
        referencia TEXT,
        lat REAL,
        lon REAL,
        pdf_path TEXT,
        criado_em TEXT
    )
    ''')
    cur.execute('''
    CREATE TABLE IF NOT EXISTS protocolos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo TEXT,
        numero TEXT,
        unidade TEXT,
        data TEXT,
        usuario TEXT,
        detalhes TEXT,
        criado_em TEXT
    )
    ''')
    conn.commit(); conn.close()

def salvar_declaracao(nome:str, comunidade:str, referencia:str, lat:Optional[float], lon:Optional[float], pdf_path:str) -> int:
    conn = get_conn(); cur = conn.cursor()
    cur.execute(
        "INSERT INTO declaracoes (nome, comunidade, referencia, lat, lon, pdf_path, criado_em) VALUES (?,?,?,?,?,?,datetime('now'))",
        (nome, comunidade, referencia, lat, lon, pdf_path)
    )
    conn.commit(); last_id = cur.lastrowid; conn.close(); return last_id

def listar_declaracoes(limit:int=50) -> List[Dict[str,Any]]:
    conn = get_conn(); cur = conn.cursor()
    cur.execute('SELECT id, nome, comunidade, referencia, lat, lon, pdf_path, criado_em FROM declaracoes ORDER BY id DESC LIMIT ?', (limit,))
    rows = cur.fetchall(); conn.close()
    keys = ['id','nome','comunidade','referencia','lat','lon','pdf_path','criado_em']
    return [dict(zip(keys, r)) for r in rows]

def salvar_protocolo(tipo:str, numero:str, unidade:str, data:str, usuario:str, detalhes:str) -> int:
    conn = get_conn(); cur = conn.cursor()
    cur.execute(
        "INSERT INTO protocolos (tipo, numero, unidade, data, usuario, detalhes, criado_em) VALUES (?,?,?,?,?,?,datetime('now'))",
        (tipo, numero, unidade, data, usuario, detalhes)
    )
    conn.commit(); last_id = cur.lastrowid; conn.close(); return last_id

def listar_protocolos(limit:int=50) -> List[Dict[str,Any]]:
    conn = get_conn(); cur = conn.cursor()
    cur.execute('SELECT id, tipo, numero, unidade, data, usuario, detalhes, criado_em FROM protocolos ORDER BY id DESC LIMIT ?', (limit,))
    rows = cur.fetchall(); conn.close()
    keys = ['id','tipo','numero','unidade','data','usuario','detalhes','criado_em']
    return [dict(zip(keys, r)) for r in rows]
