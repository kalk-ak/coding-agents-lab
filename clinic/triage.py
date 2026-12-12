"""Turn one patient's vital signs into flags and a triage colour.

Teaching code for the coding-agents course. NOT for clinical use.
The rules live in docs/SPEC.md; this file should match it exactly.

A patient is a dict with the keys used below, for example:
    {"patient_id": "P001", "heart_rate": 72, "resp_rate": 14, "spo2": 98,
     "temp_c": 36.8, "sbp": 118, "dbp": 76}
"""

from clinic.vitals import shock_index


def vital_flags(patient):
    """Return the list of flags for a patient, in the order of the SPEC table."""
    flags = []
    if patient["heart_rate"] > 100:
        flags.append("tachycardia")
    if patient["heart_rate"] < 50:
        flags.append("bradycardia")
    if patient["resp_rate"] > 20:
        flags.append("tachypnea")
    if patient["spo2"] < 92:
        flags.append("low_oxygen")
    if patient["temp_c"] >= 38.0:
        flags.append("fever")
    if patient["sbp"] < 90:
        flags.append("hypotension")
    return flags


def triage_colour(patient):
    """Return "red", "yellow" or "green" for a patient (see docs/SPEC.md)."""
    index = shock_index(patient["heart_rate"], patient["sbp"])
    if patient["spo2"] < 90 or patient["sbp"] < 90 or index > 1.0:
        return "red"
    if vital_flags(patient):
        return "yellow"
    return "green"
