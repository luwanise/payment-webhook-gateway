import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional


class Logger:
    def __init__(self, name: str = "app"):
        """Initialize a configured logger instance."""
        self.logger = logging.getLogger(name)
        self._configured = False

    def setup(self, log_level: int = logging.INFO, log_file: Optional[str] = None):
        """Setup logging configuration."""
        if self._configured:
            return

        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)

        # File handler if specified
        if log_file:
            log_dir = Path(log_file).parent
            log_dir.mkdir(exist_ok=True, parents=True)

            file_handler = RotatingFileHandler(
                log_file,
                maxBytes=10 * 1024 * 1024,  # 10MB
                backupCount=5,
            )
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)

        self.logger.setLevel(log_level)
        self._configured = True

    def get_logger(self) -> logging.Logger:
        """Get the configured logger instance."""
        if not self._configured:
            self.setup()
        return self.logger


# Application-wide logger instance
app_logger = Logger("app")


def setup_application_logging():
    """Setup default application logging configuration."""
    app_logger.setup(log_level=logging.INFO)
