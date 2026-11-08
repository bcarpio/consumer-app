"""consumer-app main module: imports from shared-lib (the PRODUCER) and calls
its functions across the repo boundary."""

from shared_lib.math_utils import add, multiply
from shared_lib.string_utils import shout


def compute_total(x, y, z):
    """Cross-repo: calls shared_lib.math_utils.add and .multiply."""
    return add(multiply(x, y), z)


def greet(name):
    """Cross-repo: calls shared_lib.string_utils.shout."""
    return shout("hello " + name)
