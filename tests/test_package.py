"""The package installs and imports alongside auto-optimal-control."""

from importlib.metadata import version

from auto_optimal_control.problem import OptimalControlProblem

import white_whale_robotics


def test_version_matches_the_installed_distribution() -> None:
    assert white_whale_robotics.__version__ == version("white-whale-robotics")


def test_auto_optimal_control_is_importable() -> None:
    assert OptimalControlProblem.__module__ == "auto_optimal_control.problem"
