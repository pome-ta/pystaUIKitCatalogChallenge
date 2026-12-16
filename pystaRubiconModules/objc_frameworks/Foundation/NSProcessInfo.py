from ctypes import Structure
from enum import IntEnum, IntFlag

from pyrubicon.objc import ObjCClass  # api
from pyrubicon.objc import NSInteger  # types


# ref: [NSProcessInfo.rs - source](https://docs.rs/objc2-foundation/0.3.2/src/objc2_foundation/generated/NSProcessInfo.rs.html#31-49)
class NSOperatingSystemVersion(Structure):
  _fields_ = [
    ('majorVersion', NSInteger),
    ('minorVersion', NSInteger),
    ('patchVersion', NSInteger),
  ]


# ref: [NSProcessInfo.rs - source](https://docs.rs/objc2-foundation/0.3.2/src/objc2_foundation/generated/NSProcessInfo.rs.html#210-240)
class NSActivityOptions(IntFlag):
  idleDisplaySleepDisabled = 1 << 40
  idleSystemSleepDisabled = 1 << 20
  suddenTerminationDisabled = 1 << 14
  automaticTerminationDisabled = 1 << 15
  animationTrackingEnabled = 1 << 45
  trackingEnabled = 1 << 46

  userInitiated = 0x00FFFFFF | idleSystemSleepDisabled
  userInitiatedAllowingIdleSystemSleep = userInitiated & ~idleSystemSleepDisabled
  background = 0xFF
  latencyCritical = 0xFF00000000
  userInteractive = userInitiated | latencyCritical


# ref: [NSProcessInfo.rs - source](https://docs.rs/objc2-foundation/0.3.2/src/objc2_foundation/generated/NSProcessInfo.rs.html#308-322)
class NSProcessInfoThermalState(IntEnum):
  nominal = 0
  fair = 1
  serious = 2
  critical = 3


NSProcessInfo = ObjCClass('NSProcessInfo')
NSProcessInfo.declare_class_property('processInfo')

_process_info_class = NSProcessInfo.processInfo.objc_class

# `operatingSystemVersion.majorVersion` などを名前で読み取れるように
_version_getter = _process_info_class._cache_property_accessor(
  'operatingSystemVersion')
_version_getter.restype = NSOperatingSystemVersion

# `isOperatingSystemAtLeastVersion:` に同じ構造体を値渡しできるように
_version_check = _process_info_class._cache_method(
  'isOperatingSystemAtLeastVersion:')
_version_check.method_argtypes = [NSOperatingSystemVersion]

