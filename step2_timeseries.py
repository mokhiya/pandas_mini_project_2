import pandas as pd

def prepare_data_with_timeseries(df):
    """
    This functions changes Date columns to Datetime index
    and sorts them according to data
    """
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.set_index("Date")
    df = df.sort_index()
    return df