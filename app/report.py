"""consumer-app report module: a second cross-repo consumer of shared_lib.add."""

from shared_lib.math_utils import add


def summarize(values):
    """Cross-repo: repeatedly calls shared_lib.math_utils.add."""
    total = 0
    for value in values:
        total = add(total, value)
    return total
