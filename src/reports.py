
import pandas as pd

def produtividade_por_lote(conn):
    sql = """
        SELECT L.id, L.cod_lote, L.area_ha,
               NVL(SUM(C.kg),0) as kg_total,
               CASE WHEN SUM(C.kg) > 0 THEN ROUND(AVG(C.brix),2) ELSE NULL END as brix_medio
          FROM LOTE_GOJI L
          LEFT JOIN COLHEITA C ON C.lote_id = L.id
         GROUP BY L.id, L.cod_lote, L.area_ha
         ORDER BY L.id
    """
    with conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
    data = [dict(zip(cols, r)) for r in rows]
    for d in data:
        d["KG_HA"] = round(d["KG_TOTAL"] / d["AREA_HA"], 3) if d["AREA_HA"] else None
    df = pd.DataFrame(data)
    return df, data


def custo_receita_margem(conn):
    sql = """
        WITH c_insumo AS (
          SELECT lote_id, NVL(SUM(custo_total),0) custo_insumo FROM APLICACAO_INSUMO GROUP BY lote_id
        ),
        c_mo AS (
          SELECT lote_id, NVL(SUM(mao_obra),0) custo_mo FROM COLHEITA GROUP BY lote_id
        ),
        receita AS (
          SELECT lote_id, NVL(SUM(kg*preco_kg),0) receita FROM VENDA GROUP BY lote_id
        )
        SELECT L.id, L.cod_lote,
               NVL(i.custo_insumo,0)+NVL(m.custo_mo,0) AS custo_total,
               NVL(r.receita,0) AS receita,
               NVL(r.receita,0)-(NVL(i.custo_insumo,0)+NVL(m.custo_mo,0)) AS margem
          FROM LOTE_GOJI L
          LEFT JOIN c_insumo i ON i.lote_id = L.id
          LEFT JOIN c_mo m ON m.lote_id = L.id
          LEFT JOIN receita r ON r.lote_id = L.id
         ORDER BY L.id
    """
    with conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
    data = [dict(zip(cols, r)) for r in rows]
    df = pd.DataFrame(data)
    return df, data
