from .constants import _get_const


class UIFontTextStyle:
  # [UIFontDescriptor.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIFontDescriptor.rs.html#78)
  body: str = str(_get_const('UIFontTextStyleBody'))
  callout: str = str(_get_const('UIFontTextStyleCallout'))
  caption1: str = str(_get_const('UIFontTextStyleCaption1'))
  caption2: str = str(_get_const('UIFontTextStyleCaption2'))
  footnote: str = str(_get_const('UIFontTextStyleFootnote'))
  headline: str = str(_get_const('UIFontTextStyleHeadline'))
  subheadline: str = str(_get_const('UIFontTextStyleSubheadline'))
  largeTitle: str = str(_get_const('UIFontTextStyleLargeTitle'))
  extraLargeTitle: str = str(_get_const('UIFontTextStyleExtraLargeTitle'))
  extraLargeTitle2: str = str(_get_const('UIFontTextStyleExtraLargeTitle2'))
  title1: str = str(_get_const('UIFontTextStyleTitle1'))
  title2: str = str(_get_const('UIFontTextStyleTitle2'))
  title3: str = str(_get_const('UIFontTextStyleTitle3'))
