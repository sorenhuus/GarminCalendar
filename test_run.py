#!/usr/bin/env python3
"""Test: opretter én løbetur i dag for at verificere at Garmin API virker."""

from datetime import date

from garmin_auth import login

api = login()
print("✓ Logget ind!\n")

workout = {
    "workoutName": "TEST - 3km løb",
    "sportType": {"sportTypeId": 1, "sportTypeKey": "running"},
    "workoutSegments": [{
        "segmentOrder": 1,
        "sportType": {"sportTypeId": 1, "sportTypeKey": "running"},
        "workoutSteps": [{
            "type": "ExecutableStepDTO",
            "stepOrder": 1,
            "stepType": {"stepTypeId": 3, "stepTypeKey": "interval"},
            "endCondition": {"conditionTypeId": 3, "conditionTypeKey": "distance"},
            "endConditionValue": 3000,
            "targetType": {"workoutTargetTypeId": 1, "workoutTargetTypeKey": "no.target"},
        }],
    }],
}

print("Opretter test-workout…")
result = api.upload_workout(workout)
workout_id = result["workoutId"]
print(f"✓ Workout oprettet (id: {workout_id})")

print(f"Planlægger til i dag ({date.today()})…")
api.schedule_workout(workout_id, date.today().isoformat())
print("✓ Planlagt!\n")
print("Tjek din Garmin Connect kalender — du bør se 'TEST - 3km løb' i dag.")
print(f"\nWorkout ID: {workout_id}  (gem det hvis du vil slette den bagefter)")
