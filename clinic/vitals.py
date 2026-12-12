"""Vital-sign calculations for the triage dashboard.

Teaching code for the coding-agents course. NOT for clinical use.
The rules live in docs/SPEC.md; this file should match it exactly.
"""


def bmi(weight_kg, height_m):
    """Return body-mass index: weight in kilograms over height in metres squared."""
    if height_m <= 0:
        raise ValueError("height_m must be positive")
    return weight_kg / (height_m ** 2)


def bmi_category(value):
    """Return the adult BMI category for a BMI value (see docs/SPEC.md)."""
    if value < 18.5:
        return "underweight"
    elif value <= 25.0:
        return "normal"
    elif value < 30.0:
        return "overweight"
    else:
        return "obese"


def mean_arterial_pressure(sbp, dbp):
    """Return mean arterial pressure in mmHg, rounded to 1 decimal."""
    average_pressure = (sbp + dbp) / 2
    return round(average_pressure, 1)


def shock_index(heart_rate, sbp):
    """Return heart rate divided by systolic pressure, rounded to 2 decimals."""
    if sbp <= 0:
        raise ValueError("sbp must be positive")
    return round(heart_rate / sbp, 2)
