from .models import (
    BreakerPosition,
    ProcessConfig,
    ProcessSnapshot
)

from .electrical_calculations import calculate_feeder_current


class ProcessSimulator:
    """Model a healthy source and an ideal feeder with manually advanced ticks."""

    def __init__(self, config: ProcessConfig | None = None) -> None:
        if config is not None and not isinstance(config, ProcessConfig):
            raise ValueError("Invalid process configuration")

        self._config = config if config is not None else ProcessConfig()

        self._breaker_position = BreakerPosition.OPEN
        self._tick = 0
        self._transition_count = 0

        self.get_snapshot()

    @property
    def breaker_position(self) -> BreakerPosition:
        return self._breaker_position

    @property
    def transition_count(self) -> int:
        return self._transition_count

    def _calculate_bus_voltage(self) -> float:
        return (
            self._config.source_voltage_kv
            / self._config.transformer_ratio
        )

    def _build_snapshot(
        self,
        tick: int,
        breaker_position: BreakerPosition
    ) -> ProcessSnapshot:

        bus_voltage = self._calculate_bus_voltage()

        if breaker_position == BreakerPosition.CLOSED:
            active_power = self._config.nominal_active_power_mw
            reactive_power = self._config.nominal_reactive_power_mvar

        elif breaker_position == BreakerPosition.OPEN:
            active_power = 0.0
            reactive_power = 0.0

        else:
            raise ValueError("Uncertain breaker position")

        feeder_current = calculate_feeder_current(
            active_power,
            reactive_power,
            bus_voltage
        )

        return ProcessSnapshot(
            tick=tick,
            breaker_position=breaker_position,
            source_valid=True,
            bus_voltage_kv=bus_voltage,
            feeder_current_a=feeder_current,
            active_power_mw=active_power,
            reactive_power_mvar=reactive_power,
            frequency_hz=self._config.frequency_hz
        )

    def get_snapshot(self) -> ProcessSnapshot:
        return self._build_snapshot(
            tick=self._tick,
            breaker_position=self._breaker_position
        )

    def _apply_breaker_position(
        self,
        target_position: BreakerPosition
    ) -> bool:

        if (
            not isinstance(target_position, BreakerPosition)
            or target_position not in (
                BreakerPosition.OPEN,
                BreakerPosition.CLOSED
            )
        ):
            raise ValueError("Invalid target breaker position")

        if target_position == self._breaker_position:
            return False

        # Validate proposed state before committing
        self._build_snapshot(
            tick=self._tick,
            breaker_position=target_position
        )

        # Commit state transition
        self._breaker_position = target_position
        self._transition_count += 1

        return True

    def advance_tick(self) -> ProcessSnapshot:

        next_tick = self._tick + 1

        snapshot = self._build_snapshot(
            tick=next_tick,
            breaker_position=self._breaker_position
        )

        self._tick = next_tick

        return snapshot
