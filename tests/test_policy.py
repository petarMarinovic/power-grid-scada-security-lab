import pytest

from scada_lab.process.models import BreakerPosition

from scada_lab.control.models import (
    ControlContext,
    DecisionReason
)

from scada_lab.control.policy import LocalControlPolicy


@pytest.fixture
def policy():
    return LocalControlPolicy()


@pytest.fixture
def approved_context():
    return ControlContext(
        remote_enabled=True,
        supervisor_approved=True
    )


def test_remote_disabled(policy):
    decision = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        ControlContext()
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.REMOTE_DISABLED


def test_missing_approval(policy):
    decision = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        ControlContext(remote_enabled=True)
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.NOT_APPROVED


def test_approved_close(policy, approved_context):
    decision = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        approved_context
    )

    assert decision.allowed is True
    assert decision.reason == DecisionReason.ALLOWED


def test_approved_open(policy, approved_context):
    decision = policy.evaluate(
        BreakerPosition.CLOSED,
        BreakerPosition.OPEN,
        approved_context
    )

    assert decision.allowed is True
    assert decision.reason == DecisionReason.ALLOWED


def test_trip_latch_blocks_close(policy):
    context = ControlContext(
        remote_enabled=True,
        supervisor_approved=True,
        trip_latched=True
    )

    decision = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        context
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.TRIP_LATCHED


def test_invalid_state(policy):
    context = ControlContext(
        remote_enabled=True,
        supervisor_approved=True,
        state_valid=False
    )

    decision = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        context
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.INVALID_STATE


@pytest.mark.parametrize(
    "position",
    [
        BreakerPosition.INTERMEDIATE,
        BreakerPosition.INDETERMINATE,
        "OPEN",
        1,
        None,
    ]
)
def test_invalid_current_position(
    policy,
    approved_context,
    position
):
    decision = policy.evaluate(
        position,
        BreakerPosition.CLOSED,
        approved_context
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.INVALID_STATE


@pytest.mark.parametrize(
    "target",
    [
        BreakerPosition.INTERMEDIATE,
        BreakerPosition.INDETERMINATE,
        "CLOSED",
        2,
        True,
        None,
    ]
)
def test_invalid_target(policy, approved_context, target):
    decision = policy.evaluate(
        BreakerPosition.OPEN,
        target,
        approved_context
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.INVALID_TARGET


@pytest.mark.parametrize(
    "position",
    [
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
    ]
)
def test_duplicate_operation(
    policy,
    approved_context,
    position
):
    decision = policy.evaluate(
        position,
        position,
        approved_context
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.ALREADY_IN_POSITION


@pytest.mark.parametrize(
    "context",
    [
        None,
        {},
        "invalid",
        ControlContext(
            remote_enabled="False",
            supervisor_approved=True
        ),
        ControlContext(
            remote_enabled=True,
            supervisor_approved="False"
        ),
        ControlContext(
            remote_enabled=True,
            supervisor_approved=True,
            trip_latched=0
        ),
        ControlContext(
            remote_enabled=True,
            supervisor_approved=True,
            state_valid=1
        ),
    ]
)
def test_invalid_context(policy, context):
    decision = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        context
    )

    assert decision.allowed is False
    assert decision.reason == DecisionReason.INVALID_CONTEXT


def test_policy_is_deterministic(policy, approved_context):
    first = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        approved_context
    )

    second = policy.evaluate(
        BreakerPosition.OPEN,
        BreakerPosition.CLOSED,
        approved_context
    )

    assert first == second