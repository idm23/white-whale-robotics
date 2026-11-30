"""A robotics motion planning stack built on auto-optimal-control.

Robot models, tasks and planners are written as optimal control problems and
solved with ``auto_optimal_control``'s indirect (Pontryagin) machinery.
"""

from importlib.metadata import version as _version

__version__ = _version("white-whale-robotics")
