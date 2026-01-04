from burnout_index import calculate_burnout_index

sample_student = {
    "study_hours": 2.5,
    "sleep_hours": 5.5,
    "screen_time": 7,
    "attendance": 75,
    "assignment_delay": 90,
    "mood": 2
}

index = calculate_burnout_index(sample_student)
print("🔥 Burnout Index:", index)
