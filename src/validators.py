
from datetime import datetime

def eh_float(txt: str) -> bool:
    try:
        float(txt.replace(',', '.'))
        return True
    except Exception:
        return False

def as_float(txt: str) -> float:
    return float(txt.replace(',', '.'))

def eh_int(txt: str) -> bool:
    try:
        int(txt)
        return True
    except Exception:
        return False

def faixa_0a100(valor: float) -> bool:
    return 0.0 <= valor <= 100.0

def eh_data_ymd(txt: str) -> bool:
    try:
        datetime.strptime(txt, '%Y-%m-%d')
        return True
    except Exception:
        return False

def prompt_float(msg: str, minimo: float | None = None, maximo: float | None = None) -> float:
    while True:
        v = input(msg).strip()
        if not eh_float(v):
            print('Valor inválido. Use número (ex.: 10.5).'); continue
        x = as_float(v)
        if minimo is not None and x < minimo:
            print(f'Valor deve ser >= {minimo}.'); continue
        if maximo is not None and x > maximo:
            print(f'Valor deve ser <= {maximo}.'); continue
        return x

def prompt_int(msg: str, minimo: int | None = None, maximo: int | None = None) -> int:
    while True:
        v = input(msg).strip()
        if not eh_int(v):
            print('Valor inválido. Use inteiro (ex.: 10).'); continue
        x = int(v)
        if minimo is not None and x < minimo:
            print(f'Valor deve ser >= {minimo}.'); continue
        if maximo is not None and x > maximo:
            print(f'Valor deve ser <= {maximo}.'); continue
        return x

def prompt_data(msg: str) -> str:
    while True:
        v = input(msg + ' (YYYY-MM-DD): ').strip()
        if not eh_data_ymd(v):
            print('Data inválida. Formato esperado: YYYY-MM-DD.'); continue
        return v
