"""Leitura e gravação dos registros em JSON."""
import json
from pathlib import Path

ARQUIVO = Path(__file__).resolve().parent / 'dados' / 'encomendas.json'


def carregar(arquivo=ARQUIVO):
    arquivo = Path(arquivo)
    if not arquivo.exists():
        return []
    with arquivo.open(encoding='utf-8') as f:
        return json.load(f)


def salvar(registros, arquivo=ARQUIVO):
    arquivo = Path(arquivo)
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    temporario = arquivo.with_suffix('.tmp')
    with temporario.open('w', encoding='utf-8') as f:
        json.dump(registros, f, ensure_ascii=False, indent=4)
    temporario.replace(arquivo)
