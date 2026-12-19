from enum import IntEnum, IntFlag


# ref: [UIModalPresentationStyle | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uimodalpresentationstyle)
class UIModalPresentationStyle(IntEnum):
  # [UIViewController.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIViewController.rs.html#41-64)
  #[doc(alias = "UIModalPresentationFullScreen")]
  fullScreen = 0
  #[doc(alias = "UIModalPresentationPageSheet")]
  pageSheet = 1
  #[doc(alias = "UIModalPresentationFormSheet")]
  formSheet = 2
  #[doc(alias = "UIModalPresentationCurrentContext")]
  currentContext = 3
  #[doc(alias = "UIModalPresentationCustom")]
  custom = 4
  #[doc(alias = "UIModalPresentationOverFullScreen")]
  overFullScreen = 5
  #[doc(alias = "UIModalPresentationOverCurrentContext")]
  overCurrentContext = 6
  #[doc(alias = "UIModalPresentationPopover")]
  popover = 7
  #[doc(alias = "UIModalPresentationBlurOverFullScreen")]
  blurOverFullScreen = 8
  #[doc(alias = "UIModalPresentationNone")]
  none = -1
  #[doc(alias = "UIModalPresentationAutomatic")]
  automatic = -2
