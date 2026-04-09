from floom import app, save_artifact, save_dataframe
import pandas as pd


@app.action
def analyze(data: str, include_nulls: bool = False) -> dict:
    """Upload CSV text, get summary statistics and a cleaned CSV download."""
    df = pd.read_csv(pd.io.common.StringIO(data))
    total_rows = len(df)

    if not include_nulls:
        df = df.dropna()

    save_dataframe(df, "cleaned.csv")
    save_artifact("stats.html", df.describe().to_html())

    return {
        "rows": len(df),
        "rows_dropped": total_rows - len(df),
        "columns": list(df.columns),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
    }
