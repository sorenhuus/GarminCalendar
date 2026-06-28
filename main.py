#!/usr/bin/env python3
"""
Opretter løbeprogrammet i Garmin Connect kalender.

Datoer: Uge 1 starter 29. juni 2026 (mandag = næste uge).
        7 uger — løbet falder præcis på lørdag 15. august (uge 7).
"""

from datetime import date, timedelta
from garmin_auth import login

# ── KONFIGURATION ────────────────────────────────────────────────────────────

WEEK_1_START = date(2026, 6, 29)  # Mandag — uge 1 starter næste uge

# Ugedag offset fra mandag (0=man, 1=tirs, 2=ons, 3=tors, 4=fre, 5=lør, 6=søn)
KORT_LØB_1 = 0   # Mandag
KORT_LØB_2 = 2   # Onsdag
LANG_LØB   = 4   # Fredag

RACE_DATO = date(2026, 8, 15)     # Selve løbsdagen (lørdag)

# Løbeprogram: (kort1_km, kort2_km, lang_km, uge-beskrivelse)
PROGRAM = [
    ( 5,  5, 10, "Uge 1 – Fladt terræn"),
    ( 5,  6, 13, "Uge 2 – Let trail på den lange tur"),
    ( 6,  6, 16, "Uge 3"),
    ( 4,  4, 10, "Uge 4 – Deload"),
    ( 6,  7, 20, "Uge 5 – Roligt tempo på den lange tur"),
    ( 7,  7, 24, "Uge 6 – Peak uge, længste tur inden løbet"),
    ( 4,  3, 32, "Uge 7 – LØBSUGE"),
]

# ── GARMIN API ───────────────────────────────────────────────────────────────

def opret_workout(navn: str, distance_m: int) -> dict:
    return {
        "workoutName": navn,
        "sportType": {"sportTypeId": 1, "sportTypeKey": "running"},
        "workoutSegments": [{
            "segmentOrder": 1,
            "sportType": {"sportTypeId": 1, "sportTypeKey": "running"},
            "workoutSteps": [{
                "type": "ExecutableStepDTO",
                "stepOrder": 1,
                "stepType": {"stepTypeId": 3, "stepTypeKey": "interval"},
                "endCondition": {"conditionTypeId": 3, "conditionTypeKey": "distance"},
                "endConditionValue": distance_m,
                "targetType": {"workoutTargetTypeId": 1, "workoutTargetTypeKey": "no.target"},
            }],
        }],
    }


def opret_og_planlæg(api, navn: str, km: float, dato: date) -> bool:
    try:
        result = api.upload_workout(opret_workout(navn, int(km * 1000)))
        api.schedule_workout(result["workoutId"], dato.isoformat())
        ugedag = ["man", "tirs", "ons", "tors", "fre", "lør", "søn"][dato.weekday()]
        print(f"  ✓  {dato.strftime('%d/%m')} ({ugedag})  {navn}")
        return True
    except Exception as exc:
        print(f"  ✗  {dato}: {navn}  —  {exc}")
        return False


# ── MAIN ─────────────────────────────────────────────────────────────────────

def main() -> None:
    print("═══════════════════════════════════════")
    print("   Garmin Connect — Løbeprogram 2026   ")
    print("═══════════════════════════════════════\n")

    api = login()
    print("✓ Logget ind!\n")

    ok = fejl = 0

    for uge_nr, (km1, km2, km_lang, beskrivelse) in enumerate(PROGRAM, start=1):
        uge_start = WEEK_1_START + timedelta(weeks=uge_nr - 1)
        print(f"── {beskrivelse} (uge starter {uge_start.strftime('%d/%m')}) ──")

        runs = [
            (km1, uge_start + timedelta(days=KORT_LØB_1), f"U{uge_nr} {km1}km"),
            (km2, uge_start + timedelta(days=KORT_LØB_2), f"U{uge_nr} {km2}km"),
        ]
        if uge_nr == 7:
            runs.append((km_lang, RACE_DATO, f"TRAIL RACE {km_lang}km"))
        else:
            runs.append((km_lang, uge_start + timedelta(days=LANG_LØB), f"U{uge_nr} {km_lang}km lang"))

        for km, dato, navn in runs:
            if opret_og_planlæg(api, navn, km, dato):
                ok += 1
            else:
                fejl += 1
        print()

    print("═══════════════════════════════════════")
    print(f"  ✓ {ok} workouts oprettet")
    if fejl:
        print(f"  ✗ {fejl} fejl — tjek output ovenfor")
    print("═══════════════════════════════════════")


if __name__ == "__main__":
    main()
