
from pathlib import Path
import pandas as pd
import json


def save_parquet(df, file_path):
    file_path = Path(file_path)

    file_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_parquet(file_path, index=False)


def load_parquet(file_path, columns=None):
    file_path = Path(file_path)

    return pd.read_parquet(file_path, columns=columns)

def save_json(data, file_path):
    file_path = Path(file_path)

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
