import pytest

from scada_lab.process.electrical_calculations import (
    calculate_apparent_power,
    calculate_feeder_current
)


@pytest.mark.parametrize(
    "active, reactive, expected",
    [
        (2.0, 0.6, 2.0880613018),
        (0.0, 0.0, 0.0),
        (3.0, 4.0, 5.0),
        (2.0, 0.0, 2.0),
        (0.0, 0.6, 0.6),
        (-3.0, -4.0, 5.0),
    ]
)
def test_apparent_power(active, reactive, expected):
    result = calculate_apparent_power(active, reactive)

    assert result == pytest.approx(expected, abs=1e-8)


@pytest.mark.parametrize(
    "active, reactive, voltage, expected",
    [
        (2.0, 0.6, 20.0, 60.2771377334),
        (0.0, 0.0, 20.0, 0.0),
        (2.0, 0.0, 20.0, 57.735026919),
        (0.0, 0.6, 20.0, 17.320508076),
        (2.0, 0.6, 10.0, 120.5542754668),
    ]
)
def test_feeder_current(active, reactive, voltage, expected):
    result = calculate_feeder_current(
        active,
        reactive,
        voltage
    )

    assert result == pytest.approx(expected, abs=1e-6)


@pytest.mark.parametrize(
    "voltage",
    [
        0.0,
        -20.0,
        float("nan"),
        float("inf"),
        float("-inf"),
        True,
        "20",
        None,
    ]
)
def test_invalid_voltage(voltage):
    with pytest.raises(ValueError):
        calculate_feeder_current(2.0, 0.6, voltage)


@pytest.mark.parametrize(
    "power",
    [
        float("nan"),
        float("inf"),
        float("-inf"),
        True,
        "2.0",
        None,
    ]
)
def test_invalid_power(power):
    with pytest.raises(ValueError):
        calculate_apparent_power(power, 0.6)

    with pytest.raises(ValueError):
        calculate_apparent_power(2.0, power)


def test_apparent_power_overflow():
    with pytest.raises(ValueError):
        calculate_apparent_power(1.7e308, 1.7e308)


def test_feeder_current_overflow():
    with pytest.raises(ValueError):
        calculate_feeder_current(1e308, 0.0, 20.0)