from clinic.triage import triage_colour, vital_flags


def make_patient(**changes):
    """Return a healthy adult, with any vital sign overridden by keyword."""
    patient = {
        "patient_id": "TEST",
        "heart_rate": 72,
        "resp_rate": 14,
        "spo2": 98,
        "temp_c": 36.8,
        "sbp": 118,
        "dbp": 76,
    }
    patient.update(changes)
    return patient


def test_healthy_patient_has_no_flags():
    assert vital_flags(make_patient()) == []


def test_flags_come_in_spec_order():
    patient = make_patient(heart_rate=115, spo2=90)
    assert vital_flags(patient) == ["tachycardia", "low_oxygen"]


def test_green_when_no_flags():
    assert triage_colour(make_patient()) == "green"


def test_yellow_for_fever_alone():
    assert triage_colour(make_patient(temp_c=38.5)) == "yellow"


def test_red_for_very_low_oxygen():
    assert triage_colour(make_patient(spo2=86)) == "red"


def test_red_for_high_shock_index():
    patient = make_patient(heart_rate=130, sbp=100)
    assert triage_colour(patient) == "red"
