
import json, os
from datetime import datetime

def exportar_json(obj, caminho: str):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def append_log(msg: str, caminho: str):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(caminho, 'a', encoding='utf-8') as f:
        f.write(f'[{ts}] {msg}
')
