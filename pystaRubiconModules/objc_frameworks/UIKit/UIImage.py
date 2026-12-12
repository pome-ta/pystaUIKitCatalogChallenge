from enum import IntEnum


class UIImageRenderingMode(IntEnum):
  # [UIImage.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIImage.rs.html#68)
  #[doc(alias = "UIImageRenderingModeAutomatic")]
  automatic = 0
  #[doc(alias = "UIImageRenderingModeAlwaysOriginal")]
  alwaysOriginal = 1
  #[doc(alias = "UIImageRenderingModeAlwaysTemplate")]
  alwaysTemplate = 2
