from ..process.models import BreakerPosition

from .models import (
    ControlContext,
    ControlDecision,
    DecisionReason
)


class LocalControlPolicy:
    """Evaluate one request without mutating process state or approvals."""

    def evaluate(
        self,
        current_position: BreakerPosition,
        target_position: BreakerPosition,
        context: ControlContext,
    ) -> ControlDecision:
        if not isinstance(context, ControlContext):
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.INVALID_CONTEXT
            )

        # Validate context attributes
        context_flags = (
            context.remote_enabled,
            context.supervisor_approved,
            context.trip_latched,
            context.state_valid
        )

        if not all(
            isinstance(flag, bool)
            for flag in context_flags
        ):
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.INVALID_CONTEXT
            )

        # Validate requested position
        if (
            not isinstance(target_position, BreakerPosition)
            or target_position not in (
                BreakerPosition.OPEN,
                BreakerPosition.CLOSED
            )
        ):
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.INVALID_TARGET
            )

        # Check remote control mode
        if not context.remote_enabled:
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.REMOTE_DISABLED
            )

        # Check supervisor authorization
        if not context.supervisor_approved:
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.NOT_APPROVED
            )

        # Validate actual equipment state
        if (
            not context.state_valid
            or not isinstance(current_position, BreakerPosition)
            or current_position not in (
                BreakerPosition.OPEN,
                BreakerPosition.CLOSED
            )
        ):
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.INVALID_STATE
            )

        if context.trip_latched and target_position == BreakerPosition.CLOSED:
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.TRIP_LATCHED
            )

        if current_position == target_position:
            return ControlDecision(
                allowed=False,
                reason=DecisionReason.ALREADY_IN_POSITION
            )

        return ControlDecision(
            allowed=True,
            reason=DecisionReason.ALLOWED
        )
