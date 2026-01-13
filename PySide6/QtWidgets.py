# QtWidgets shim delegating to PyQt6
try:
    from PyQt6.QtWidgets import *
except Exception as e:
    raise ImportError("PyQt6 is required as a fallback for QtWidgets. Install PyQt6 or remove this shim.") from e
