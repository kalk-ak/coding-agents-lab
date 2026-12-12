# Clinic toolkit spec

This file is the **source of truth**. When the code and this file disagree, the code is wrong.
The thresholds are simplified for teaching. **Not for clinical use.**

## 1. Body-mass index (BMI)

`bmi = weight_kg / height_m²`. Height must be positive; otherwise raise `ValueError`.

| Category      | BMI range          |
| ------------- | ------------------ |
| `underweight` | below 18.5         |
| `normal`      | 18.5 up to 25.0    |
| `overweight`  | 25.0 up to 30.0    |
| `obese`       | 30.0 and above     |

A value exactly on a boundary belongs to the **higher** category: 18.5 is `normal`, 25.0 is `overweight`,
30.0 is `obese`.

## 2. Mean arterial pressure (MAP)

`MAP = (SBP + 2 × DBP) / 3`, rounded to 1 decimal. Example: 120/80 gives 93.3.

## 3. Shock index (SI)

`SI = heart_rate / SBP`, rounded to 2 decimals. SBP must be positive; otherwise raise `ValueError`.

## 4. Vital-sign flags

`vital_flags(patient)` returns every flag that applies, **in the order of this table**.

| Flag          | Rule                |
| ------------- | ------------------- |
| `tachycardia` | heart_rate > 100    |
| `bradycardia` | heart_rate < 50     |
| `tachypnea`   | resp_rate > 20      |
| `low_oxygen`  | spo2 < 92           |
| `fever`       | temp_c ≥ 38.0       |
| `hypotension` | sbp < 90            |

## 5. Triage colour

`triage_colour(patient)` returns one of three colours, checked in this order:

1. `red` if **any** of: spo2 < 90, sbp < 90, shock index ≥ 1.0
2. `yellow` if the patient has at least one flag
3. `green` otherwise
