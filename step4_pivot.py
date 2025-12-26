
def cretae_pivot_table(df):
    """
    
    """
    pivot_table = df.pivot_table(
        values= 'Steps',
        index= df.index,
        columns= 'Major',
        aggfunc= 'mean'
    )
    
    return pivot_table