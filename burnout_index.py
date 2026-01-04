def calculate_burnout_index(student):
    """
    student: dictionary with student behavior values
    returns: burnout index score (float)
    """

    # Normalized risk factors
    sleep_risk = max(0, 7 - student["sleep_hours"])        # ideal sleep = 7
    study_risk = max(0, 4 - student["study_hours"])        # ideal study = 4
    screen_risk = max(0, student["screen_time"] - 5)      # safe screen = 5 hrs
    delay_risk = student["assignment_delay"] / 60          # convert to hours
    mood_risk = 5 - student["mood"]                         # max mood = 5

    # Weighted burnout index
    burnout_index = (
        0.30 * sleep_risk +
        0.25 * study_risk +
        0.20 * screen_risk +
        0.15 * delay_risk +
        0.10 * mood_risk
    )

    return round(burnout_index, 2)
