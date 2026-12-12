from enum import IntEnum


class UIUserInterfaceSizeClass(IntEnum):
  # [UIInterface.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIInterface.rs.html#41-48)
  #[doc(alias = "UIUserInterfaceSizeClassUnspecified")]
  unspecified = 0
  #[doc(alias = "UIUserInterfaceSizeClassCompact")]
  compact = 1
  #[doc(alias = "UIUserInterfaceSizeClassRegular")]
  regular = 2

