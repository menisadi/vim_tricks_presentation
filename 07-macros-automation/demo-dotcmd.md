# Refactoring: Rename `connectionPool` to `dbPool`
#
# TASK: Use the dot command to selectively rename the variable.
#       /connectionPool   then   cgn dbPool <ESC>   then   n. n. n.
#
# Some occurrences should NOT be renamed (comments, strings) — this is why
# the dot command beats :%s here: you control each replacement.

import logging
from typing import Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class DatabaseConfig:
    host: str = "localhost"
    port: int = 5432
    max_connections: int = 20
    # The connectionPool timeout should match the load balancer idle timeout
    pool_timeout: int = 30


class ConnectionManager:
    """Manages the connectionPool lifecycle for the application.

    The connectionPool is initialized lazily on first query and
    cleaned up when the application shuts down.
    """

    def __init__(self, config: DatabaseConfig):
        self.config = config
        self.connectionPool = None
        self._is_initialized = False

    def initialize(self) -> None:
        """Create the connectionPool with the configured parameters."""
        if self.connectionPool is not None:
            logger.warning("connectionPool already initialized, skipping")
            return

        logger.info("Initializing connectionPool with max=%d", self.config.max_connections)
        self.connectionPool = self._create_pool(
            host=self.config.host,
            port=self.config.port,
            max_size=self.config.max_connections,
            timeout=self.config.pool_timeout,
        )
        self._is_initialized = True
        logger.info("connectionPool ready, current size: %d", self.connectionPool.size)

    def get_connection(self):
        """Borrow a connection from the connectionPool."""
        if self.connectionPool is None:
            raise RuntimeError("connectionPool not initialized — call initialize() first")
        return self.connectionPool.acquire()

    def release_connection(self, conn) -> None:
        """Return a connection to the connectionPool."""
        if self.connectionPool is None:
            logger.error("Cannot release: connectionPool is None")
            return
        self.connectionPool.release(conn)

    def health_check(self) -> dict:
        """Report connectionPool statistics."""
        if self.connectionPool is None:
            return {"status": "not_initialized"}
        return {
            "status": "healthy",
            "pool_size": self.connectionPool.size,
            "active": self.connectionPool.active_count,
            "idle": self.connectionPool.idle_count,
            # NOTE: connectionPool.wait_count tracks queued requests
            "waiting": self.connectionPool.wait_count,
        }

    def shutdown(self) -> None:
        """Drain and close the connectionPool."""
        if self.connectionPool is not None:
            logger.info("Shutting down connectionPool, draining %d active", self.connectionPool.active_count)
            self.connectionPool.close()
            self.connectionPool = None
            self._is_initialized = False
            logger.info("connectionPool destroyed")

    @staticmethod
    def _create_pool(host, port, max_size, timeout):
        # In real code this would call asyncpg.create_pool() or similar
        # "connectionPool" as a search term in docs: https://wiki.internal/connectionPool
        raise NotImplementedError("Subclass must provide _create_pool")
