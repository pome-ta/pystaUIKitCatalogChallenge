from enum import IntEnum


# ref: [UICollectionLayoutListAppearance | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uicollectionlayoutlistappearance?language=objc)
class UICollectionLayoutListAppearance(IntEnum):
  # [UICollectionLayoutList.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UICollectionLayoutList.rs.html#17-28)
  #[doc(alias = "UICollectionLayoutListAppearancePlain")]
  plain = 0
  #[doc(alias = "UICollectionLayoutListAppearanceGrouped")]
  grouped = 1
  #[doc(alias = "UICollectionLayoutListAppearanceInsetGrouped")]
  insetGrouped = 2
  #[doc(alias = "UICollectionLayoutListAppearanceSidebar")]
  sidebar = 3
  #[doc(alias = "UICollectionLayoutListAppearanceSidebarPlain")]
  sidebarPlain = 4

