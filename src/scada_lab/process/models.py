from dataclasses import dataclass
from enum import Enum

from .electrical_calculations import (
    validate_finite_number,
    calculate_feeder_current
)


def _validate_positive(
    name: str,
    value: float
) -> None:

    validate_finite_number(name, value)

    if value <= 0:
        raise ValueError(f"{name} must be positive")


def _validate_nonnegative(
    name: str,
    value: float
) -> None:

    validate_finite_number(name, value)

    if value < 0:
        raise ValueError(f"{name} must be nonnegative")


class BreakerPosition(Enum):
    INTERMEDIATE = 0
    OPEN = 1
    CLOSED = 2
    INDETERMINATE = 3


@dataclass(frozen=True)
class ProcessConfig:
    source_voltage_kv: float = 110.0
    transformer_ratio: float = 5.5
    nominal_active_power_mw: float = 2.0
    nominal_reactive_power_mvar: float = 0.6
    frequency_hz: float = 50.0
    tick_interval_s: float = 1.0

    def __post_init__(self) -> None:

        _validate_positive(
            "source_voltage_kv",
            self.source_voltage_kv
        )

        _validate_positive(
            "transformer_ratio",
            self.transformer_ratio
        )

        _validate_nonnegative(
            "nominal_active_power_mw",
            self.nominal_active_power_mw
        )

        _validate_nonnegative(
            "nominal_reactive_power_mvar",
            self.nominal_reactive_power_mvar
        )

        _validate_positive(
            "frequency_hz",
            self.frequency_hz
        )

        _validate_positive(
            "tick_interval_s",
            self.tick_interval_s
        )

        # Validate derived bus voltage
        bus_voltage = (
            self.source_voltage_kv
            / self.transformer_ratio
        )

        _validate_positive(
            "derived_bus_voltage_kv",
            bus_voltage
        )

        # Validate nominal closed-state current
        calculate_feeder_current(
            self.nominal_active_power_mw,
            self.nominal_reactive_power_mvar,
            bus_voltage
        )


@dataclass(frozen=True)
class ProcessSnapshot:
    tick: int
    breaker_position: BreakerPosition
    source_valid: bool
    bus_voltage_kv: float
    feeder_current_a: float
    active_power_mw: float
    reactive_power_mvar: float
    frequency_hz: float