"""Small Observer implementation for domain events."""
from collections import defaultdict
from collections.abc import Callable
import logging

logger = logging.getLogger("resume_analyzer.events")
Observer = Callable[[dict], None]


class EventBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list[Observer]] = defaultdict(list)

    def subscribe(self, event_name: str, observer: Observer) -> None:
        if observer not in self._subscribers[event_name]:
            self._subscribers[event_name].append(observer)

    def publish(self, event_name: str, payload: dict) -> None:
        # Observers receive identifiers and aggregate values only, never resume text.
        for observer in tuple(self._subscribers[event_name]):
            observer(payload)


def _log_analysis_completed(payload: dict) -> None:
    logger.info(
        "analysis.completed analysis_id=%s resume_id=%s coverage_score=%s",
        payload.get("analysis_id"), payload.get("resume_id"), payload.get("coverage_score"),
    )


event_bus = EventBus()
event_bus.subscribe("analysis.completed", _log_analysis_completed)
