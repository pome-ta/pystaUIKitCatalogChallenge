from enum import IntEnum


# ref: [UIListContentTextAlignment | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uilistcontenttextalignment)
class UIListContentTextAlignment(IntEnum):
  # [UIListContentTextProperties.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIListContentTextProperties.rs.html#17-24)
  #doc(alias = "UIListContentTextAlignmentNatural")]
  natural = 0
  #[doc(alias = "UIListContentTextAlignmentCenter")]
  center = 1
  #[doc(alias = "UIListContentTextAlignmentJustified")]
  justified = 2

