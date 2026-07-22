from datetime import datetime
from pathlib import Path

import pandas as pd

def get_aniversariantes(social, saude):
    so_social = social[~social['cpf'].isin(saude['cpf'])]
    todos = pd.concat([so_social, saude], ignore_index=True).sort_values('nome')

    if 'data' in todos.columns:
        todos['data'] = pd.to_datetime(todos['data'], errors='coerce').dt.strftime('%d/%m/%Y')
    return todos

def gerar_csv_aniversariantes(df):
    df.to_csv('aniversariantes.csv', index=False, sep=';', encoding = 'utf-8-sig')

