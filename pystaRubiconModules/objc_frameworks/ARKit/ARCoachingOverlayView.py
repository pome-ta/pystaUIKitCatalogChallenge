from enum import IntEnum, IntFlag

__all__: list[str] = [
  'ARCoachingGoal',
]


class ARCoachingGoal(IntEnum):
  tracking = 0
  horizontalPlane = 1
  verticalPlane = 2
  anyPlane = 3
  geoTracking = 4

