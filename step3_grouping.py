
def calculate_and_group_data(df):
    """
    This functions changes Date columns to Datetime index
    and sorts them according to data
    """
    major_steps = df.groupby("Major").agg({
        "Steps": "mean",
        "StudyHours": "mean"
    }).rename(columns={"Steps": "AvgDailySteps", 
                       "StudyHours": "AvgStudyHours"})
    
    return major_steps