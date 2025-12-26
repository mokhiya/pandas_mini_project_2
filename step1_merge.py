
def merge_students_activity(activity, students):
    """
    This functions merges two tables: activities and students
    according to 'StudentID' column
    keeping all data in activities table
    """
    df = activity.merge(students, on= "StudentID", how= "left")
    return df