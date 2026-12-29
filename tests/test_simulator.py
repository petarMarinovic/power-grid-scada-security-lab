import pytest

from scada_lab.process.models import (
    BreakerPosition,
    ProcessConfig
)

from scada_lab.process.simulator import ProcessSimulator


@pytest.fixture
def simulator():
    return ProcessSimulator()


def test_initial_state(simulator):
    snapshot = simulator.get_snapshot()

    assert snapshot.tick == 0
    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert snapshot.source_valid is True

    assert snapshot.bus_voltage_kv == pytest.approx(20.0)
    assert snapshot.feeder_current_a == 0.0
    assert snapshot.active_power_mw == 0.0
    assert snapshot.reactive_power_mvar == 0.0
    assert snapshot.frequency_hz == pytest.approx(50.0)

    assert simulator.transition_count == 0


def test_closed_breaker_measurements(simulator):
    changed = simulator._apply_breaker_position(
        BreakerPosition.CLOSED
    )

    snapshot = simulator.get_snapshot()

    assert changed is True
    assert snapshot.breaker_position == BreakerPosition.CLOSED

    assert snapshot.bus_voltage_kv == pytest.approx(20.0)
    assert snapshot.feeder_current_a == pytest.approx(
        60.2771377334,
        abs=1e-6
    )

    assert snapshot.active_power_mw == pytest.approx(2.0)
    assert snapshot.reactive_power_mvar == pytest.approx(0.6)
    assert snapshot.frequency_hz == pytest.approx(50.0)

    assert simulator.transition_count == 1


def test_opening_disconnects_load(simulator):
    simulator._apply_breaker_position(BreakerPosition.CLOSED)
    simulator._apply_breaker_position(BreakerPosition.OPEN)

    snapshot = simulator.get_snapshot()

    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert snapshot.bus_voltage_kv == pytest.approx(20.0)
    assert snapshot.feeder_current_a == 0.0
    assert snapshot.active_power_mw == 0.0
    assert snapshot.reactive_power_mvar == 0.0

    assert simulator.transition_count == 2


def test_duplicate_transition(simulator):
    assert simulator._apply_breaker_position(
        BreakerPosition.CLOSED
    ) is True

    before = simulator.get_snapshot()

    assert simulator._apply_breaker_position(
        BreakerPosition.CLOSED
    ) is False

    assert simulator.get_snapshot() == before
    assert simulator.transition_count == 1


@pytest.mark.parametrize(
    "target",
    [
        BreakerPosition.INTERMEDIATE,
        BreakerPosition.INDETERMINATE,
        1,
        2,
        "CLOSED",
        None,
    ]
)
def test_invalid_transition_does_not_change_state(
    simulator,
    target
):
    before = simulator.get_snapshot()
    count = simulator.transition_count

    with pytest.raises(ValueError):
        simulator._apply_breaker_position(target)

    assert simulator.get_snapshot() == before
    assert simulator.transition_count == count


def test_advance_tick(simulator):
    assert simulator.get_snapshot().tick == 0
    assert simulator.advance_tick().tick == 1
    assert simulator.advance_tick().tick == 2
    assert simulator.advance_tick().tick == 3

    assert simulator.transition_count == 0


def test_snapshot_does_not_advance_tick(simulator):
    first = simulator.get_snapshot()
    second = simulator.get_snapshot()

    assert first == second
    assert first.tick == 0


def test_switching_does_not_advance_tick(simulator):
    simulator.advance_tick()

    simulator._apply_breaker_position(
        BreakerPosition.CLOSED
    )

    assert simulator.get_snapshot().tick == 1


def test_previous_snapshot_remains_unchanged(simulator):
    old_snapshot = simulator.get_snapshot()

    simulator._apply_breaker_position(
        BreakerPosition.CLOSED
    )

    assert old_snapshot.breaker_position == BreakerPosition.OPEN
    assert old_snapshot.feeder_current_a == 0.0


def test_custom_configuration():
    config = ProcessConfig(
        source_voltage_kv=110.0,
        transformer_ratio=11.0
    )

    simulator = ProcessSimulator(config)

    simulator._apply_breaker_position(
        BreakerPosition.CLOSED
    )

    snapshot = simulator.get_snapshot()

    assert snapshot.bus_voltage_kv == pytest.approx(10.0)
    assert snapshot.feeder_current_a == pytest.approx(
        120.5542754668,
        abs=1e-6
    )


def test_invalid_config_object():
    with pytest.raises(ValueError):
        ProcessSimulator(config="invalid")


def test_failed_tick_does_not_commit(simulator, monkeypatch):
    before = simulator.get_snapshot()

    def fail_snapshot(*args, **kwargs):
        raise ValueError("Synthetic calculation failure")

    with monkeypatch.context() as patch:
        patch.setattr(
            simulator,
            "_build_snapshot",
            fail_snapshot
        )

        with pytest.raises(ValueError):
            simulator.advance_tick()

    assert simulator.get_snapshot() == before


def test_failed_transition_does_not_commit(
    simulator,
    monkeypatch
):
    before = simulator.get_snapshot()
    count = simulator.transition_count

    def fail_snapshot(*args, **kwargs):
        raise ValueError("Synthetic calculation failure")

    with monkeypatch.context() as patch:
        patch.setattr(
            simulator,
            "_build_snapshot",
            fail_snapshot
        )

        with pytest.raises(ValueError):
            simulator._apply_breaker_position(
                BreakerPosition.CLOSED
            )

    assert simulator.get_snapshot() == before
    assert simulator.transition_count == count


def test_deterministic_simulation():
    def run_scenario():
        simulator = ProcessSimulator()

        snapshots = [simulator.get_snapshot()]

        simulator._apply_breaker_position(
            BreakerPosition.CLOSED
        )

        snapshots.append(simulator.get_snapshot())
        snapshots.append(simulator.advance_tick())

        simulator._apply_breaker_position(
            BreakerPosition.OPEN
        )

        snapshots.append(simulator.get_snapshot())
        snapshots.append(simulator.advance_tick())

        return snapshots, simulator.transition_count

    assert run_scenario() == run_scenario()