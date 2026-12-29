from ..control.models import ControlContext, ControlDecision
from ..control.policy import LocalControlPolicy
from .models import BreakerPosition, ProcessConfig, ProcessSnapshot
from .simulator import ProcessSimulator


class ProcessOwner:
    """Coordinate one simulated feeder. Callers must serialize all operations."""

    def __init__(self, config: ProcessConfig | None = None) -> None:
        self._simulator = ProcessSimulator(config)
        self._policy = LocalControlPolicy()

        self._remote_enabled = False
        self._trip_latched = False
        self._approved_target: BreakerPosition | None = None

    @property
    def transition_count(self) -> int:
        return self._simulator.transition_count

    def get_snapshot(self) -> ProcessSnapshot:
        return self._simulator.get_snapshot()

    def advance_tick(self) -> ProcessSnapshot:
        """Advance one logical step without waiting for wall-clock time."""
        return self._simulator.advance_tick()

    def set_remote_enabled(self, enabled: bool) -> None:
        """Disable or enable remote requests. Disabling revokes pending approval."""
        if not isinstance(enabled, bool):
            raise ValueError("Remote mode must be a boolean")

        self._remote_enabled = enabled

        if not enabled:
            self._approved_target = None

    def approve_operation(self, target_position: BreakerPosition) -> None:
        """Arm one target while remote mode is enabled. Never replace a grant."""
        if not isinstance(target_position, BreakerPosition) or target_position not in (
            BreakerPosition.OPEN,
            BreakerPosition.CLOSED,
        ):
            raise ValueError("Invalid target position")

        if not self._remote_enabled:
            raise RuntimeError("Remote control is disabled")

        if self._approved_target is not None:
            raise RuntimeError("An outstanding approval already exists")

        self._approved_target = target_position

    @property
    def trip_latched(self) -> bool:
        return self._trip_latched

    @property
    def remote_enabled(self) -> bool:
        return self._remote_enabled

    def request_position(self, target_position: BreakerPosition) -> ControlDecision:
        """Consume any approval on this attempt, including denial or failure."""
        supervisor_approved = (
            isinstance(target_position, BreakerPosition)
            and self._approved_target is not None
            and self._approved_target == target_position
        )

        self._approved_target = None

        snapshot = self._simulator.get_snapshot()

        context = ControlContext(
            remote_enabled=self._remote_enabled,
            supervisor_approved=supervisor_approved,
            trip_latched=self._trip_latched,
            state_valid=snapshot.source_valid,
        )

        decision = self._policy.evaluate(
            current_position=snapshot.breaker_position,
            target_position=target_position,
            context=context,
        )

        if decision.allowed:
            self._simulator._apply_breaker_position(target_position)

        return decision

    def trip(self) -> ProcessSnapshot:
        """Inhibit closing before attempting to open. Keep the latch on failure."""
        self._trip_latched = True
        self._approved_target = None

        self._simulator._apply_breaker_position(BreakerPosition.OPEN)

        return self._simulator.get_snapshot()

    def reset_trip(self) -> ProcessSnapshot:
        """Clear the latch only when open with a valid source. Disable remote mode."""
        snapshot = self._simulator.get_snapshot()

        if snapshot.breaker_position != BreakerPosition.OPEN:
            raise RuntimeError("Cannot reset trip while breaker is not open")

        if not snapshot.source_valid:
            raise RuntimeError("Cannot reset trip while source is invalid")

        self._approved_target = None
        self._remote_enabled = False
        self._trip_latched = False

        return snapshot

