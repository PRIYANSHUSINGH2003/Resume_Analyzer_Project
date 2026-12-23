"""Application configuration. Settings is a process-wide Singleton."""
from __future__ import annotations

import os
from threading import Lock


class Settings:
    _instance: "Settings | None" = None
    _lock = Lock()

    def __new__(cls) -> "Settings":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        if getattr(self, "_initialized", False):
            return
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///./resume_analyzer.db")
        self.max_upload_bytes = int(os.getenv("MAX_UPLOAD_BYTES", str(5 * 1024 * 1024)))
        self.skills_file = os.getenv("SKILLS_FILE", "config/skills.txt")
        self._initialized = True


def get_settings() -> Settings:
    return Settings()
