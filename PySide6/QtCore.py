# QtCore shim delegating to PyQt6 and mapping `pyqtSignal` -> `Signal`
try:
    from PyQt6.QtCore import *
    # Provide a `Signal` alias expected by code written for PySide6
    try:
        from PyQt6.QtCore import pyqtSignal as Signal  # type: ignore
    except Exception:
        # If pyqtSignal not available, try to provide a minimal placeholder (should not be needed)
        class Signal:
            def __init__(self, *args, **kwargs):
                raise RuntimeError("Signal placeholder used; install PyQt6 or a working PySide6")
except Exception as e:
    raise ImportError("PyQt6 is required as a fallback for QtCore. Install PyQt6 or remove this shim.") from e
