from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class ControlContext:
    remote_enabled: bool = False
    supervisor_approved: bool = False
    trip_latched: bool = False
    state_valid: bool = True


class DecisionReason(Enum):
    ALLOWED = "allowed"
    INVALID_CONTEXT = "invalid_context"
    INVALID_TARGET = "invalid_target"
    REMOTE_DISABLED = "remote_disabled"
    NOT_APPROVED = "not_approved"
    INVALID_STATE = "invalid_state"
    TRIP_LATCHED = "trip_latched"
    ALREADY_IN_POSITION = "already_in_position"


@dataclass(frozen=True)
class ControlDecision:
    allowed: bool
    reason: DecisionReason