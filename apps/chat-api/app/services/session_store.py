from collections import defaultdict, deque
from threading import Lock

from app.schemas import ChatMessage


class InMemorySessionStore:
    """Process-local session history for lab use only."""

    def __init__(self, max_messages: int = 20) -> None:
        self._max_messages = max_messages
        self._sessions: dict[str, deque[ChatMessage]] = defaultdict(
            lambda: deque(maxlen=self._max_messages)
        )
        self._lock = Lock()

    def get(self, session_id: str) -> list[ChatMessage]:
        with self._lock:
            return list(self._sessions.get(session_id, []))

    def append(self, session_id: str, messages: list[ChatMessage]) -> None:
        with self._lock:
            bucket = self._sessions[session_id]
            for message in messages:
                bucket.append(message)

    def clear(self, session_id: str) -> None:
        with self._lock:
            self._sessions.pop(session_id, None)
