"""The package installs and imports alongside auto-optimal-control."""

from importlib.metadata import version

import white_whale_robotics


def test_version_matches_the_installed_distribution():
    assert white_whale_robotics.__version__ == version("white-whale-robotics")


def test_auto_optimal_control_is_importable():
    from auto_optimal_control.problem import OptimalControlProblem  # noqa: F401
