from enum import IntEnum


# ref: [UISplitViewControllerDisplayMode | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uisplitviewcontrollerdisplaymode?language=objc)
class UISplitViewControllerDisplayMode(IntEnum):
  # [UISplitViewController.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UISplitViewController.rs.html#17-41)
  #[doc(alias = "UISplitViewControllerDisplayModeAutomatic")]
  automatic = 0
  #[doc(alias = "UISplitViewControllerDisplayModeSecondaryOnly")]
  secondaryOnly = 1
  #[doc(alias = "UISplitViewControllerDisplayModeOneBesideSecondary")]
  oneBesideSecondary = 2
  #[doc(alias = "UISplitViewControllerDisplayModeOneOverSecondary")]
  oneOverSecondary = 3
  #[doc(alias = "UISplitViewControllerDisplayModeTwoBesideSecondary")]
  twoBesideSecondary = 4
  #[doc(alias = "UISplitViewControllerDisplayModeTwoOverSecondary")]
  twoOverSecondary = 5
  #[doc(alias = "UISplitViewControllerDisplayModeTwoDisplaceSecondary")]
  twoDisplaceSecondary = 6
  #[doc(alias = "UISplitViewControllerDisplayModePrimaryHidden")]
  #[deprecated]
  primaryHidden = secondaryOnly
  #[doc(alias = "UISplitViewControllerDisplayModeAllVisible")]
  #[deprecated]
  allVisible = oneBesideSecondary
  #[doc(alias = "UISplitViewControllerDisplayModePrimaryOverlay")]
  #[deprecated]
  PrimaryOverlay = oneOverSecondary


class UISplitViewControllerBackgroundStyle(IntEnum):
  # [UISplitViewController.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UISplitViewController.rs.html#74)
  #[doc(alias = "UISplitViewControllerBackgroundStyleNone")]
  none = 0
  #[doc(alias = "UISplitViewControllerBackgroundStyleSidebar")]
  sidebar = 1


# ref: [UISplitViewControllerStyle | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uisplitviewcontrollerstyle?language=objc)
class UISplitViewControllerStyle(IntEnum):
  # [UISplitViewController.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UISplitViewController.rs.html#96-104)
  #[doc(alias = "UISplitViewControllerStyleUnspecified")]
  #[deprecated]
  unspecified = 0
  #[doc(alias = "UISplitViewControllerStyleDoubleColumn")]
  doubleColumn = 1
  #[doc(alias = "UISplitViewControllerStyleTripleColumn")]
  tripleColumn = 2


# ref: [UISplitViewControllerColumn | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uisplitviewcontrollercolumn?language=objc)
class UISplitViewControllerColumn(IntEnum):
  # [UISplitViewController.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UISplitViewController.rs.html#119-130)
  #[doc(alias = "UISplitViewControllerColumnPrimary")]
  primary = 0
  #[doc(alias = "UISplitViewControllerColumnSupplementary")]
  supplementary = 1
  #[doc(alias = "UISplitViewControllerColumnSecondary")]
  secondary = 2
  #[doc(alias = "UISplitViewControllerColumnCompact")]
  compact = 3
  #[doc(alias = "UISplitViewControllerColumnInspector")]
  inspector = 4
