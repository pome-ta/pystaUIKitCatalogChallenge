from enum import IntFlag, IntEnum


class UIMenuElementAttributes(IntFlag):
  #[doc(alias = "UIMenuElementAttributesDisabled")]
  disabled = 1 << 0
  #[doc(alias = "UIMenuElementAttributesDestructive")]
  destructive = 1 << 1
  #[doc(alias = "UIMenuElementAttributesHidden")]
  hidden = 1 << 2
  '''
  /// Indicates that the menu should remain presented after firing
  /// the element's action rather than dismissing as it normally does.
  /// This attribute has no effect on Mac Catalyst.
  '''
  #[doc(alias = "UIMenuElementAttributesKeepsMenuPresented")]
  keepsMenuPresented = 1 << 3


# ref: [UIMenuElementState | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uimenuelementstate?language=objc)
class UIMenuElementState(IntEnum):
  # [UIMenuElement.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIMenuElement.rs.html#15-22)
  #[doc(alias = "UIMenuElementStateOff")]
  off = 0
  #[doc(alias = "UIMenuElementStateOn")]
  on = 1
  #[doc(alias = "UIMenuElementStateMixed")]
  mixed = 2
