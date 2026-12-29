from dataclasses import replace

import pytest

from scada_lab.control.models import DecisionReason
from scada_lab.process.models import BreakerPosition, ProcessConfig
from scada_lab.process.owner import ProcessOwner


@pytest.fixture
def owner():
    return ProcessOwner()


def close_breaker(owner):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is True


def test_initial_state(owner):
    snapshot = owner.get_snapshot()

    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert snapshot.feeder_current_a == 0.0
    assert snapshot.bus_voltage_kv == pytest.approx(20.0)

    assert owner.remote_enabled is False
    assert owner.trip_latched is False
    assert owner.transition_count == 0


def test_remote_disabled_rejection(owner):
    before = owner.get_snapshot()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.REMOTE_DISABLED

    assert owner.get_snapshot() == before
    assert owner.transition_count == 0


def test_unapproved_command_rejection(owner):
    owner.set_remote_enabled(True)

    before = owner.get_snapshot()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.NOT_APPROVED

    assert owner.get_snapshot() == before
    assert owner.transition_count == 0


def test_approved_close(owner):
    close_breaker(owner)

    snapshot = owner.get_snapshot()

    assert snapshot.breaker_position == BreakerPosition.CLOSED

    assert snapshot.feeder_current_a == pytest.approx(
        60.2771377334,
        abs=1e-6
    )

    assert owner.transition_count == 1


def test_approved_open(owner):
    close_breaker(owner)

    owner.approve_operation(BreakerPosition.OPEN)

    decision = owner.request_position(
        BreakerPosition.OPEN
    )

    snapshot = owner.get_snapshot()

    assert decision.allowed is True
    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert snapshot.feeder_current_a == 0.0
    assert snapshot.bus_voltage_kv == pytest.approx(20.0)

    assert owner.transition_count == 2


def test_approval_is_single_use(owner):
    close_breaker(owner)

    before = owner.get_snapshot()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.NOT_APPROVED

    assert owner.get_snapshot() == before
    assert owner.transition_count == 1


def test_mismatched_target_consumes_approval(owner):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    before = owner.get_snapshot()

    first = owner.request_position(BreakerPosition.OPEN)
    second = owner.request_position(BreakerPosition.CLOSED)

    assert first.reason == DecisionReason.NOT_APPROVED
    assert second.reason == DecisionReason.NOT_APPROVED

    assert owner.get_snapshot() == before
    assert owner.transition_count == 0


def test_cannot_overwrite_approval(owner):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    with pytest.raises(RuntimeError):
        owner.approve_operation(BreakerPosition.OPEN)

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is True
    assert owner.transition_count == 1


def test_cannot_approve_when_remote_disabled(owner):
    with pytest.raises(RuntimeError):
        owner.approve_operation(BreakerPosition.CLOSED)

    assert owner.transition_count == 0


@pytest.mark.parametrize(
    "target",
    [BreakerPosition.INTERMEDIATE, BreakerPosition.INDETERMINATE, "CLOSED", 2, True, None],
)
def test_invalid_approval_preserves_existing_grant(owner, target):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    with pytest.raises(ValueError, match="Invalid target position"):
        owner.approve_operation(target)

    assert owner.transition_count == 0
    assert owner.request_position(BreakerPosition.CLOSED).allowed
    assert owner.transition_count == 1


@pytest.mark.parametrize("operation", ["get_snapshot", "_apply_breaker_position"])
def test_failed_request_consumes_approval(owner, monkeypatch, operation):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)
    before = owner.get_snapshot()

    def fail(*args):
        raise ValueError("Synthetic process failure")

    with monkeypatch.context() as patch:
        patch.setattr(owner._simulator, operation, fail)
        with pytest.raises(ValueError, match="Synthetic process failure"):
            owner.request_position(BreakerPosition.CLOSED)

    assert owner.get_snapshot() == before
    assert owner.transition_count == 0
    rejected = owner.request_position(BreakerPosition.CLOSED)
    assert rejected.reason == DecisionReason.NOT_APPROVED
    close_breaker(owner)
    assert owner.transition_count == 1


def test_remote_disable_revokes_approval(owner):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    owner.set_remote_enabled(False)
    owner.set_remote_enabled(True)

    before = owner.get_snapshot()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.reason == DecisionReason.NOT_APPROVED
    assert owner.get_snapshot() == before
    assert owner.transition_count == 0


def test_approved_duplicate_causes_no_transition(owner):
    close_breaker(owner)

    owner.approve_operation(BreakerPosition.CLOSED)

    before = owner.get_snapshot()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.ALREADY_IN_POSITION
    assert owner.get_snapshot() == before
    assert owner.transition_count == 1


@pytest.mark.parametrize(
    "target",
    [
        BreakerPosition.INTERMEDIATE,
        BreakerPosition.INDETERMINATE,
        "CLOSED",
        2,
        None,
    ]
)
def test_invalid_target_rejected(owner, target):
    owner.set_remote_enabled(True)

    before = owner.get_snapshot()

    decision = owner.request_position(target)

    assert decision.allowed is False
    assert decision.reason == DecisionReason.INVALID_TARGET
    assert owner.get_snapshot() == before
    assert owner.transition_count == 0


def test_invalid_request_consumes_approval(owner):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    before = owner.get_snapshot()

    invalid = owner.request_position("invalid")
    subsequent = owner.request_position(BreakerPosition.CLOSED)

    assert invalid.reason == DecisionReason.INVALID_TARGET
    assert subsequent.reason == DecisionReason.NOT_APPROVED
    assert owner.get_snapshot() == before
    assert owner.transition_count == 0


@pytest.mark.parametrize(
    "enabled",
    ["True", "False", 1, 0, None]
)
def test_invalid_remote_mode(owner, enabled):
    with pytest.raises(ValueError):
        owner.set_remote_enabled(enabled)

    assert owner.remote_enabled is False


def test_protection_trip(owner):
    close_breaker(owner)

    snapshot = owner.trip()

    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert snapshot.feeder_current_a == 0.0
    assert owner.trip_latched is True
    assert owner.transition_count == 2


def test_trip_works_when_remote_disabled(owner):
    close_breaker(owner)
    owner.set_remote_enabled(False)

    snapshot = owner.trip()

    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert owner.trip_latched is True
    assert owner.transition_count == 2


def test_trip_when_already_open(owner):
    owner.trip()

    assert owner.trip_latched is True
    assert owner.transition_count == 0


def test_repeated_trip(owner):
    close_breaker(owner)

    owner.trip()
    owner.trip()

    assert owner.trip_latched is True
    assert owner.transition_count == 2


def test_failed_trip_keeps_inhibit_and_revokes_approval(owner, monkeypatch):
    close_breaker(owner)
    owner.approve_operation(BreakerPosition.OPEN)

    def fail(target):
        raise ValueError("Synthetic opening failure")

    with monkeypatch.context() as patch:
        patch.setattr(owner._simulator, "_apply_breaker_position", fail)
        with pytest.raises(ValueError, match="Synthetic opening failure"):
            owner.trip()

    assert owner.trip_latched
    assert owner.get_snapshot().breaker_position == BreakerPosition.CLOSED
    assert owner.transition_count == 1
    rejected = owner.request_position(BreakerPosition.OPEN)
    assert rejected.reason == DecisionReason.NOT_APPROVED
    with pytest.raises(RuntimeError, match="not open"):
        owner.reset_trip()

    assert owner.trip().breaker_position == BreakerPosition.OPEN
    assert owner.trip_latched
    assert owner.transition_count == 2


def test_trip_revokes_pending_approval(owner):
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    owner.trip()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.reason == DecisionReason.NOT_APPROVED
    assert owner.trip_latched is True
    assert owner.transition_count == 0


def test_trip_latch_prevents_reclosing(owner):
    close_breaker(owner)
    owner.trip()

    owner.approve_operation(BreakerPosition.CLOSED)

    before = owner.get_snapshot()

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.TRIP_LATCHED

    assert owner.get_snapshot() == before
    assert owner.transition_count == 2


def test_reset_clears_latch_without_closing(owner):
    close_breaker(owner)
    owner.trip()

    count = owner.transition_count

    snapshot = owner.reset_trip()

    assert snapshot.breaker_position == BreakerPosition.OPEN
    assert snapshot.feeder_current_a == 0.0
    assert snapshot.bus_voltage_kv == pytest.approx(20.0)

    assert owner.trip_latched is False
    assert owner.remote_enabled is False
    assert owner.transition_count == count


def test_reset_while_closed_is_rejected(owner):
    close_breaker(owner)

    before = owner.get_snapshot()

    with pytest.raises(RuntimeError):
        owner.reset_trip()

    assert owner.get_snapshot() == before
    assert owner.transition_count == 1


def test_invalid_source_prevents_reset_until_recovery(owner, monkeypatch):
    opened = owner.trip()
    invalid = replace(opened, source_valid=False)
    with monkeypatch.context() as patch:
        patch.setattr(owner._simulator, "get_snapshot", lambda: invalid)
        with pytest.raises(RuntimeError, match="source is invalid"):
            owner.reset_trip()

    assert owner.trip_latched
    assert owner.reset_trip() == opened
    assert not owner.trip_latched
    assert not owner.remote_enabled
    assert owner.transition_count == 0


def test_reset_revokes_pending_approval(owner):
    owner.trip()
    owner.set_remote_enabled(True)
    owner.approve_operation(BreakerPosition.CLOSED)

    owner.reset_trip()
    owner.set_remote_enabled(True)

    decision = owner.request_position(
        BreakerPosition.CLOSED
    )

    assert decision.reason == DecisionReason.NOT_APPROVED
    assert owner.transition_count == 0


def test_close_after_supervised_reset(owner):
    close_breaker(owner)

    owner.trip()
    owner.reset_trip()

    close_breaker(owner)

    assert owner.get_snapshot().breaker_position == (
        BreakerPosition.CLOSED
    )

    assert owner.trip_latched is False
    assert owner.transition_count == 3


def test_tick_advancement(owner):
    assert owner.get_snapshot().tick == 0
    assert owner.advance_tick().tick == 1
    assert owner.advance_tick().tick == 2

    assert owner.transition_count == 0


def test_owner_propagates_custom_load_and_frequency():
    config = ProcessConfig(
        nominal_active_power_mw=3.0,
        nominal_reactive_power_mvar=4.0,
        frequency_hz=60.0,
    )
    owner = ProcessOwner(config)
    close_breaker(owner)
    snapshot = owner.get_snapshot()

    assert snapshot.frequency_hz == 60.0
    assert snapshot.active_power_mw == 3.0
    assert snapshot.reactive_power_mvar == 4.0
    assert snapshot.feeder_current_a == pytest.approx(144.3375673)


def test_deterministic_owner_scenario():
    def run_scenario():
        owner = ProcessOwner()

        snapshots = [owner.get_snapshot()]

        close_breaker(owner)
        snapshots.append(owner.get_snapshot())

        owner.advance_tick()
        snapshots.append(owner.get_snapshot())

        owner.trip()
        snapshots.append(owner.get_snapshot())

        owner.reset_trip()
        snapshots.append(owner.get_snapshot())

        close_breaker(owner)
        snapshots.append(owner.get_snapshot())

        return snapshots, owner.transition_count

    assert run_scenario() == run_scenario()
