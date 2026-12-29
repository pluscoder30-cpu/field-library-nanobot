"""pytest internals — field form (Python layer).

The classical test-running machinery of this package stands as the
kappa -> 0 limit of the field form in ``_pytest._field``: the model runs
on the holographic field GPU, resident in the holographic RAM (the
holographic store); the code is the processor; CPU runs code only.
Guest-facing surfaces — durations reported to the guest, the
.pytest_cache files, captured output, the guest's own test and fixture
objects — stay guest data / guest diagnostics, never replaced by field
values.
"""

from __future__ import annotations

from _pytest import _field as _field  # noqa: F401  (field layer, resident from import)



__all__ = ["__version__", "version_tuple"]

try:
    from ._version import version as __version__
    from ._version import version_tuple
except ImportError:  # pragma: no cover
    # broken installation, we don't even try
    # unknown only works because we do poor mans version compare
    __version__ = "unknown"
    version_tuple = (0, 0, "unknown")
