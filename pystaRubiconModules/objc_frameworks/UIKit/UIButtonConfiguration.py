from enum import IntEnum


class UIButtonConfigurationCornerStyle(IntEnum):
  # [UIButtonConfiguration.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIButtonConfiguration.rs.html#84)
  #[doc(alias = "UIButtonConfigurationCornerStyleFixed")]
  fixed = -1
  #[doc(alias = "UIButtonConfigurationCornerStyleDynamic")]
  dynamic = 0
  #[doc(alias = "UIButtonConfigurationCornerStyleSmall")]
  small = 1
  #[doc(alias = "UIButtonConfigurationCornerStyleMedium")]
  medium = 2
  #[doc(alias = "UIButtonConfigurationCornerStyleLarge")]
  large = 3
  #[doc(alias = "UIButtonConfigurationCornerStyleCapsule")]
  capsule = 4


class UIButtonConfigurationSize(IntEnum):
  # ref: [UIButtonConfiguration.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIButtonConfiguration.rs.html#25-34)
  #[doc(alias = "UIButtonConfigurationSizeMedium")]
  medium = 0
  #[doc(alias = "UIButtonConfigurationSizeSmall")]
  small = 1
  #[doc(alias = "UIButtonConfigurationSizeMini")]
  mini = 2
  #[doc(alias = "UIButtonConfigurationSizeLarge")]
  large = 3

