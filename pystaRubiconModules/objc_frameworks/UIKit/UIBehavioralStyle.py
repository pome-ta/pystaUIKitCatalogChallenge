from enum import IntEnum


class UIBehavioralStyle(IntEnum):
  # ref: [UIBehavioralStyle.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIBehavioralStyle.rs.html#15-25)
  # The system will choose the most appropriate style for the targetted platform.
  #[doc(alias = "UIBehavioralStyleAutomatic")]
  automatic = 0
  # A style and set of behaviors best for iOS/iPadOS applications
  #[doc(alias = "UIBehavioralStylePad")]
  pad = 1
  # A style and set of behaviors best for macOS applications
  #[doc(alias = "UIBehavioralStyleMac")]
  mac = 2

