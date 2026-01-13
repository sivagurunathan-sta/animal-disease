# Local compatibility shim package named `PySide6`.
# This package provides minimal submodules (`QtWidgets`, `QtCore`, `QtGui`) by delegating to PyQt6.
# Purpose: allow the application to run on systems where PySide6 binary fails to load (DLL errors)
#           by using PyQt6 as a fallback.

__all__ = ["QtWidgets", "QtCore", "QtGui"]

# Note: This shim intentionally delegates to PyQt6; if you install a working PySide6 binary and prefer it,
# remove this shim (delete this `PySide6` directory) so the real PySide6 package can be used.
