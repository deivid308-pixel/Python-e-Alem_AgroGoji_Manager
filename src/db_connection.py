
import os
import oracledb
from dotenv import load_dotenv

def get_conn(dsn: str, user_env: str, pass_env: str):
    """Abre conexão com Oracle usando variáveis de ambiente + .env.
    dsn (exemplo geral): host:porta/SERVICE
    """
    load_dotenv()
    user = os.getenv(user_env)
    pwd = os.getenv(pass_env)
    try:
        return oracledb.connect(user=user, password=pwd, dsn=dsn)
    except Exception as e:
        print("Erro na conexão Oracle:", e)
        return None
