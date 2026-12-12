from enum import IntEnum
from .constants import _get_const

UIDeviceOrientationDidChangeNotification = str(
  _get_const('UIDeviceOrientationDidChangeNotification'))


# ref: [UIUserInterfaceIdiom | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uiuserinterfaceidiom?language=objc)
class UIUserInterfaceIdiom(IntEnum):
  # [UIDevice.rs - source](https://docs.rs/objc2-ui-kit/0.3.2/src/objc2_ui_kit/generated/UIDevice.rs.html#39-54)
  #[doc(alias = "UIUserInterfaceIdiomUnspecified")]
  unspecified = -1
  #[doc(alias = "UIUserInterfaceIdiomPhone")]
  phone = 0
  #[doc(alias = "UIUserInterfaceIdiomPad")]
  pad = 1
  #[doc(alias = "UIUserInterfaceIdiomTV")]
  tv = 2
  #[doc(alias = "UIUserInterfaceIdiomCarPlay")]
  carPlay = 3
  #[doc(alias = "UIUserInterfaceIdiomMac")]
  mac = 5
  #[doc(alias = "UIUserInterfaceIdiomVision")]
  vision = 6

