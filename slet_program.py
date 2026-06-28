#!/usr/bin/env python3
"""Sletter alle workouts fra løbeprogrammet (navn starter med 'U' + tal, 'TRAIL RACE' eller 'TEST')."""

import re
from garmin_auth import login

api = login()
print("✓ Logget ind!\n")

# Hent alle workouts (op til 200)
alle = api.get_workouts(0, 200)

mønster = re.compile(r"^(U\d+\s|TRAIL RACE|TEST\s*-)", re.IGNORECASE)
kandidater = [w for w in alle if mønster.match(w.get("workoutName", ""))]

if not kandidater:
    print("Ingen matchende workouts fundet.")
    raise SystemExit(0)

print(f"Fandt {len(kandidater)} workouts der vil blive slettet:")
for w in kandidater:
    print(f"  • {w['workoutName']}  (id: {w['workoutId']})")

svar = input(f"\nSlet alle {len(kandidater)} workouts? (ja/nej): ").strip().lower()
if svar != "ja":
    print("Annulleret.")
    raise SystemExit(0)

ok = fejl = 0
for w in kandidater:
    try:
        api.delete_workout(w["workoutId"])
        print(f"  ✓ Slettet: {w['workoutName']}")
        ok += 1
    except Exception as exc:
        print(f"  ✗ Fejl ved {w['workoutName']}: {exc}")
        fejl += 1

print(f"\n✓ {ok} slettet", end="")
if fejl:
    print(f"  ✗ {fejl} fejl")
else:
    print()
