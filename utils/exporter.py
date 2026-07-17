"""Export utilities — CSV / JSON / Markdown."""
import io
import json
import pandas as pd
from typing import Optional


def export_dataframe(df: pd.DataFrame, fmt: str = "csv") -> Optional[bytes]:
    fmt = fmt.lower()
    if fmt == "csv":
        return df.to_csv(index=False).encode("utf-8")
    if fmt == "json":
        return json.dumps(df.to_dict(orient="records"), indent=2).encode("utf-8")
    if fmt == "md":
        return df.to_markdown(index=False).encode("utf-8")
    return None