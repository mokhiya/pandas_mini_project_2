import pandas as pd
from step1_merge import merge_students_activity
from step2_timeseries import prepare_data_with_timeseries
from step3_grouping import calculate_and_group_data
from step4_pivot import cretae_pivot_table
from step5_rolling import add_rolling_avarage
from step6_expanding import add_expanding_average

# Daily student activity
activity = pd.DataFrame({
    "Date": pd.date_range("2024-03-01", periods=10),
    "StudentID": [1,1,1,2,2,2,3,3,3,3],
    "Steps": [8000, 9000, 7500, 6000, 6500, 7000, 10000, 11000, 10500, 9800],
    "StudyHours": [3, 4, 2, 2, 3, 3, 5, 6, 5, 4]
})

# Student information
students = pd.DataFrame({
    "StudentID": [1, 2, 3],
    "Major": ["CS", "Math", "CS"]
})

# Checks info
print("Activity DataFrame:")
print(activity)
print("\nStudents DataFrame:")
print(students)

# step 1: merge
df = merge_students_activity(activity=activity, students=students)
#print(df)

# step 1: timeseries
df = prepare_data_with_timeseries(df)

# step 3: GroupBy
major_stats = calculate_and_group_data(df)
print(major_stats)

pivot_table = cretae_pivot_table(df)
print("********\nPIVOT TABLE: \n", pivot_table)

window_rolling = add_rolling_avarage(df)
print("********\nROLLING TABLE: \n", window_rolling)

df = add_expanding_average(df)
print(df[['StudentID', 'StudyHours', 'Avg_Study_So_Far']])
