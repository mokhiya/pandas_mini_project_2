
def add_rolling_avarage(df):
    """
    
    """
    df['Steps_3Day_Avg'] = (
        df
        .groupby('StudentID')['Steps']
        .rolling(window=3)
        .mean()
        .reset_index(level=0, drop=True)
    )

    
    return df