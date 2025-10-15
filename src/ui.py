
import pandas as pd

def print_titulo(txt: str):
    print('
' + txt)
    print('-' * len(txt))

def print_df(df: pd.DataFrame, index: bool = False):
    if df is None or df.empty:
        print('Sem dados para exibir.')
        return
    with pd.option_context('display.width', 120, 'display.max_columns', None):
        print(df.to_string(index=index))
