from enum import IntFlag


# ref: [NSUnderlineStyle | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/nsunderlinestyle?language=objc)
class NSUnderlineStyle(IntFlag):
  # ref: [NSAttributedString.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/NSAttributedString.rs.html#134-157)
  #[doc(alias = "NSUnderlineStyleNone")]
  none = 0x00  # xxx: patternSolid ?
  #[doc(alias = "NSUnderlineStyleSingle")]
  single = 0x01
  #[doc(alias = "NSUnderlineStyleThick")]
  thick = 0x02
  #[doc(alias = "NSUnderlineStyleDouble")]
  double = 0x09
  #[doc(alias = "NSUnderlineStylePatternSolid")]
  patternSolid = 0x0000  # xxx: none ?
  #[doc(alias = "NSUnderlineStylePatternDot")]
  patternDot = 0x0100
  #[doc(alias = "NSUnderlineStylePatternDash")]
  patternDash = 0x0200
  #[doc(alias = "NSUnderlineStylePatternDashDot")]
  patternDashDot = 0x0300
  #[doc(alias = "NSUnderlineStylePatternDashDotDot")]
  patternDashDotDot = 0x0400
  #[doc(alias = "NSUnderlineStyleByWord")]
  byWord = 0x8000

