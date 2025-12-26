
def add_expanding_average(df):
    """
    
    """
    df['Avg_Study_So_Far'] = (
        df.groupby('StudentID')['StudyHours']
        .expanding()
        .mean()
        .reset_index(level=0, drop=True)
    )

    return df
