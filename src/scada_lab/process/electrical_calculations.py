import math


def validate_finite_number(name: str, value: float) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")

    try:
        finite = math.isfinite(value)
    except OverflowError:
        finite = False

    if not finite:
        raise ValueError(f"{name} must be finite")


def calculate_apparent_power(
    active_power_mw: float, reactive_power_mvar: float
) -> float:
    """Return apparent power magnitude in MVA for inputs in MW and MVAr."""
    validate_finite_number("active_power_mw", active_power_mw)
    validate_finite_number("reactive_power_mvar", reactive_power_mvar)

    apparent_power = math.hypot(active_power_mw, reactive_power_mvar)

    validate_finite_number("apparent_power_mva", apparent_power)

    return apparent_power


def calculate_feeder_current(
    active_power_mw: float,
    reactive_power_mvar: float,
    voltage_kv: float,
) -> float:
    """Return balanced line current in A using line-to-line RMS voltage in kV."""
    validate_finite_number("voltage_kv", voltage_kv)

    if voltage_kv <= 0:
        raise ValueError("Voltage must be positive")

    apparent_power_mva = calculate_apparent_power(active_power_mw, reactive_power_mvar)

    feeder_current = (apparent_power_mva / voltage_kv) * (1000 / math.sqrt(3))

    validate_finite_number("feeder_current_a", feeder_current)

    return feeder_current
