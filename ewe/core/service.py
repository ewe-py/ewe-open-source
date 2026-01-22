"""
Core Service Module.

Defines the base autonomous service class that manages lifecycle and health.
"""
from typing import Any


class Service:
    """
    Base autonomous service class.
    
    Manages lifecycle (start, stop, health) for business logic components.
    """
    
    async def start(self) -> None:
        """Initialize and start the service."""
        await self.on_start()

    async def stop(self) -> None:
        """Gracefully stop the service."""
        await self.on_stop()

    async def on_start(self) -> None:
        """Lifecycle hook: Called when service starts."""
        pass

    async def on_stop(self) -> None:
        """Lifecycle hook: Called when service stops."""
        pass

    async def health_check(self) -> dict[str, Any]:
        """
        Check service health.
        
        Returns:
            Dictionary containing health status and metrics.
        """
        return {"status": "healthy"}
