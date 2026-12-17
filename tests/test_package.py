"""The package installs and imports alongside auto-optimal-control."""

from importlib.metadata import version

from auto_optimal_control.problem import OptimalControlProblem

import white_whale_robotics


def test_version_matches_the_installed_distribution() -> None:
    """The package reports the version that pip or uv installed."""
    assert white_whale_robotics.__version__ == version("white-whale-robotics")


def test_auto_optimal_control_is_importable() -> None:
    """The solver this stack is built on resolves from the same environment."""
    assert OptimalControlProblem.__module__ == "auto_optimal_control.problem"
