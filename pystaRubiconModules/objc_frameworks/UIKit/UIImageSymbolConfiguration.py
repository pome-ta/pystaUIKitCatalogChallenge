from enum import IntEnum


# ref: [UIImage.SymbolScale | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uiimage/symbolscale?language=objc)
class UIImageSymbolScale(IntEnum):
  # [UIImageSymbolConfiguration.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIImageSymbolConfiguration.rs.html#16-27)
  #[doc(alias = "UIImageSymbolScaleDefault")]
  default = -1
  #[doc(alias = "UIImageSymbolScaleUnspecified")]
  unspecified = 0
  #[doc(alias = "UIImageSymbolScaleSmall")]
  small = 1
  #[doc(alias = "UIImageSymbolScaleMedium")]
  medium = 2
  #[doc(alias = "UIImageSymbolScaleLarge")]
  large = 3
