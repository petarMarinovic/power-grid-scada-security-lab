from dataclasses import FrozenInstanceError

import pytest

from scada_lab.process.models import (
    BreakerPosition,
    ProcessConfig,
    ProcessSnapshot
)


def test_default_config():
    config = ProcessConfig()

    assert config.source_voltage_kv == 110.0
    assert config.transformer_ratio == 5.5
    assert config.nominal_active_power_mw == 2.0
    assert config.nominal_reactive_power_mvar == 0.6
    assert config.frequency_hz == 50.0
    assert config.tick_interval_s == 1.0


def test_breaker_position_mapping():
    assert BreakerPosition.INTERMEDIATE.value == 0
    assert BreakerPosition.OPEN.value == 1
    assert BreakerPosition.CLOSED.value == 2
    assert BreakerPosition.INDETERMINATE.value == 3


@pytest.mark.parametrize(
    "parameters",
    [
        {"source_voltage_kv": 0.0},
        {"source_voltage_kv": -110.0},
        {"transformer_ratio": 0.0},
        {"transformer_ratio": -5.5},
        {"frequency_hz": 0.0},
        {"frequency_hz": -50.0},
        {"tick_interval_s": 0.0},
        {"tick_interval_s": -1.0},
        {"nominal_active_power_mw": -2.0},
        {"nominal_reactive_power_mvar": -0.6},
        {"source_voltage_kv": float("nan")},
        {"source_voltage_kv": float("inf")},
        {"source_voltage_kv": True},
        {"source_voltage_kv": "110"},
        {"nominal_active_power_mw": None},
        {
            "source_voltage_kv": 1e308,
            "transformer_ratio": 1e-308
        },
        {
            "source_voltage_kv": 1e-308,
            "transformer_ratio": 1e308
        },
        {
            "nominal_active_power_mw": 1e308,
            "nominal_reactive_power_mvar": 1e308
        },
    ]
)
def test_invalid_configuration(parameters):
    with pytest.raises(ValueError):
        ProcessConfig(**parameters)


def test_zero_load_is_valid():
    config = ProcessConfig(
        nominal_active_power_mw=0.0,
        nominal_reactive_power_mvar=0.0
    )

    assert config.nominal_active_power_mw == 0.0
    assert config.nominal_reactive_power_mvar == 0.0


def test_config_is_immutable():
    config = ProcessConfig()

    with pytest.raises(FrozenInstanceError):
        config.source_voltage_kv = 200.0


def test_snapshot_is_immutable():
    snapshot = ProcessSnapshot(
        tick=0,
        breaker_position=BreakerPosition.OPEN,
        source_valid=True,
        bus_voltage_kv=20.0,
        feeder_current_a=0.0,
        active_power_mw=0.0,
        reactive_power_mvar=0.0,
        frequency_hz=50.0
    )

    with pytest.raises(FrozenInstanceError):
        snapshot.feeder_current_a = 100.0