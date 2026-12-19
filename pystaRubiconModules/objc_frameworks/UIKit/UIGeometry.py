'''
//! Inlined from UIUtilities' UIGeometry.h, was moved from UIKit to there in
//! Xcode 26 (but it is unclear whether UIUtilities is intended to be
//! publicly exposed).
'''
# [geometry.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/geometry.rs.html#17-32)

from enum import IntEnum, IntFlag


# ref: [UIRectEdge | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uirectedge?language=objc)
class UIRectEdge(IntFlag):
  # [geometry.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/geometry.rs.html#17-32)
  #[doc(alias = "UIRectEdgeNone")]
  none = 0
  #[doc(alias = "UIRectEdgeTop")]
  top = 1 << 0
  #[doc(alias = "UIRectEdgeLeft")]
  left = 1 << 1
  #[doc(alias = "UIRectEdgeBottom")]
  bottom = 1 << 2
  #[doc(alias = "UIRectEdgeRight")]
  right = 1 << 3
  #[doc(alias = "UIRectEdgeAll")]
  all = top | left | bottom | right


# ref: [NSDirectionalRectEdge | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/nsdirectionalrectedge?language=objc)
class NSDirectionalRectEdge(IntFlag):
  # [UIGeometry.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIGeometry.rs.html#141-156)
  #[doc(alias = "NSDirectionalRectEdgeNone")]
  none = 0
  #[doc(alias = "NSDirectionalRectEdgeTop")]
  top = 1 << 0
  #[doc(alias = "NSDirectionalRectEdgeLeading")]
  leading = 1 << 1
  #[doc(alias = "NSDirectionalRectEdgeBottom")]
  bottom = 1 << 2
  #[doc(alias = "NSDirectionalRectEdgeTrailing")]
  trailing = 1 << 3
  #[doc(alias = "NSDirectionalRectEdgeAll")]
  all = top | leading | bottom | trailing
