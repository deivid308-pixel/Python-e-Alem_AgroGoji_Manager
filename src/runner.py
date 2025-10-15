
import json
from src.db_connection import get_conn
from src.reports import produtividade_por_lote, custo_receita_margem

def carregar_config():
    with open('config/config.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def teste_conexao():
    cfg = carregar_config()
    conn = get_conn(cfg['oracle']['dsn'], cfg['oracle']['user_env'], cfg['oracle']['pass_env'])
    ok = False
    try:
        if conn:
            with conn.cursor() as cur:
                cur.execute('SELECT 1 FROM dual')
                ok = (cur.fetchone()[0] == 1)
    finally:
        if conn:
            conn.close()
    return {'ok': ok}

def relatorios():
    cfg = carregar_config()
    conn = get_conn(cfg['oracle']['dsn'], cfg['oracle']['user_env'], cfg['oracle']['pass_env'])
    try:
        df_p, data_p = produtividade_por_lote(conn)
        df_f, data_f = custo_receita_margem(conn)
        return {'produtividade': data_p, 'financeiro': data_f}
    finally:
        if conn:
            conn.close()
