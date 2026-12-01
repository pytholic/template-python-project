"""my_project: one-line description."""

from my_project._version import __version__

__all__ = ["__version__", "greet"]


def greet(name: str) -> str:
    """Return a greeting. Replace this example with real code.

    Args:
        name: Name to greet.

    Returns:
        The greeting text.
    """
    return f"Hello, {name}!"
