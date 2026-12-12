import pytest

from clinic.vitals import bmi, bmi_category, mean_arterial_pressure, shock_index


def test_bmi_basic():
    assert bmi(70, 1.75) == pytest.approx(22.86, abs=0.01)


def test_bmi_rejects_zero_height():
    with pytest.raises(ValueError):
        bmi(70, 0)


def test_bmi_category_middle_of_each_range():
    assert bmi_category(17.0) == "underweight"
    assert bmi_category(22.0) == "normal"
    assert bmi_category(27.0) == "overweight"
    assert bmi_category(32.0) == "obese"


def test_mean_arterial_pressure():
    # SPEC: MAP = (SBP + 2 * DBP) / 3, so 120/80 gives 93.3
    assert mean_arterial_pressure(120, 80) == 93.3


def test_shock_index():
    assert shock_index(130, 100) == 1.3
