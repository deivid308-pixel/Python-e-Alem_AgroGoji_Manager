
import pandas as pd

# CRUDs

def cadastrar_lote(conn, cod_lote: str, variedade: str, area_ha: float, data_plantio: str):
    sql = """
        INSERT INTO LOTE_GOJI (cod_lote, variedade, area_ha, data_plantio)
        VALUES (:1, :2, :3, TO_DATE(:4,'YYYY-MM-DD'))
    """
    with conn.cursor() as cur:
        cur.execute(sql, (cod_lote, variedade, area_ha, data_plantio))
        conn.commit()


def listar_lotes_df(conn) -> pd.DataFrame:
    sql = """
        SELECT id, cod_lote, variedade, area_ha,
               TO_CHAR(data_plantio,'YYYY-MM-DD') data_plantio
          FROM LOTE_GOJI
         ORDER BY id
    """
    with conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
    return pd.DataFrame.from_records(rows, columns=cols)


def registrar_colheita(conn, lote_id: int, data_colheita: str, kg: float, brix: float, perdas_pct: float, mao_obra: float):
    sql = """
        INSERT INTO COLHEITA(lote_id, data_colheita, kg, brix, perdas_pct, mao_obra)
        VALUES (:1, TO_DATE(:2,'YYYY-MM-DD'), :3, :4, :5, :6)
    """
    with conn.cursor() as cur:
        cur.execute(sql, (lote_id, data_colheita, kg, brix, perdas_pct, mao_obra))
        conn.commit()


def registrar_venda(conn, lote_id: int, data_venda: str, cliente: str, kg: float, preco_kg: float):
    sql = """
        INSERT INTO VENDA(lote_id, data_venda, cliente, kg, preco_kg)
        VALUES (:1, TO_DATE(:2,'YYYY-MM-DD'), :3, :4, :5)
    """
    with conn.cursor() as cur:
        cur.execute(sql, (lote_id, data_venda, cliente, kg, preco_kg))
        conn.commit()
