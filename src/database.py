from sqlalchemy import create_engine
import pandas as pd

from src.config import DATABASE_PATH

engine = create_engine(f"sqlite:///{DATABASE_PATH}")


def save_data(df, table_name="market_data"):
    """
    Save dataframe to SQLite.
    """

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False,
    )


def load_data(table_name="market_data"):

    query = f"SELECT * FROM {table_name}"

    return pd.read_sql(query, engine)