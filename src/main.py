
import json, os
from src.db_connection import get_conn
from src import validators as V
from src import models as M
from src import reports as R
from src.files import exportar_json, append_log
from src.ui import print_titulo, print_df

def carregar_config():
    with open('config/config.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def menu():
    print('
=== AgroGoji Manager (CLI) ===')
    print('1 - Cadastrar Lote')
    print('2 - Registrar Colheita')
    print('3 - Registrar Venda')
    print('4 - Listar Lotes')
    print('5 - Relatórios (Produtividade / Custos & Margem)')
    print('6 - Exportar Relatórios (JSON)')
    print('0 - Sair')
    return input('Escolha -> ')

def main():
    cfg = carregar_config()
    conn = get_conn(cfg['oracle']['dsn'], cfg['oracle']['user_env'], cfg['oracle']['pass_env'])
    if not conn:
        print('Não foi possível conectar no Oracle (SQL FIAP). Ajuste dsn/credenciais em config/.env e config.json.')
        return
    export_dir = cfg['export_dir']
    log_path = os.path.join(export_dir, 'log.txt')
    while True:
        try:
            op = int(menu())
        except Exception:
            print('Digite um número válido.'); continue

        if op == 1:
            cod = input('Código do lote: ').strip()
            var = input('Variedade: ').strip()
            area = V.prompt_float('Área (ha): ', minimo=0.0001)
            data = V.prompt_data('Data plantio')
            M.cadastrar_lote(conn, cod, var, area, data)
            append_log(f'Lote cadastrado: {cod}', log_path)

        elif op == 2:
            lote_id = V.prompt_int('ID do lote: ', minimo=1)
            data_c = V.prompt_data('Data colheita')
            kg = V.prompt_float('KG colhidos: ', minimo=0)
            brix = V.prompt_float('Brix (°): ', minimo=0)
            perdas = V.prompt_float('Perdas %: ', minimo=0, maximo=100)
            mao = V.prompt_float('Custo mão de obra (R$): ', minimo=0)
            M.registrar_colheita(conn, lote_id, data_c, kg, brix, perdas, mao)
            append_log(f'Colheita registrada para lote {lote_id}', log_path)

        elif op == 3:
            lote_id = V.prompt_int('ID do lote: ', minimo=1)
            data_v = V.prompt_data('Data venda')
            cliente = input('Cliente: ').strip()
            kg = V.prompt_float('KG vendidos: ', minimo=0)
            preco = V.prompt_float('Preço por KG (R$): ', minimo=0)
            M.registrar_venda(conn, lote_id, data_v, cliente, kg, preco)
            append_log(f'Venda registrada para lote {lote_id}', log_path)

        elif op == 4:
            print_titulo('Lotes cadastrados')
            df = M.listar_lotes_df(conn)
            print_df(df, index=False)

        elif op == 5:
            print_titulo('Produtividade por Lote')
            df_prod, _ = R.produtividade_por_lote(conn)
            print_df(df_prod, index=False)
            print_titulo('Custos, Receita e Margem')
            df_fin, _ = R.custo_receita_margem(conn)
            print_df(df_fin, index=False)

        elif op == 6:
            _, data_prod = R.produtividade_por_lote(conn)
            _, data_fin = R.custo_receita_margem(conn)
            exportar_json({'produtividade': data_prod, 'custos_margem': data_fin},
                          os.path.join(export_dir, 'relatorios.json'))
            append_log('Relatórios exportados (JSON).', log_path)
            print('Exportado em assets/exports/relatorios.json')

        elif op == 0:
            print('Até logo!'); break
        else:
            print('Opção inválida.')
    try: conn.close()
    except Exception: pass

if __name__ == '__main__':
    main()
