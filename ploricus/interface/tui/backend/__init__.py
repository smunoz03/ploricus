"""Backend bridge for external TUI clients."""

from ploricus.interface.tui.backend.controller import TuiController
from ploricus.interface.tui.backend.server import TuiBackendServer


__all__ = ["TuiBackendServer", "TuiController"]
