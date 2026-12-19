from enum import IntFlag


# ref: [UIMenuOptions | Apple Developer Documentation](https://developer.apple.com/documentation/uikit/uimenuoptions?language=objc)
class UIMenuOptions(IntFlag):
  # [UIMenu.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UIMenu.rs.html#19-34)
  # Show children inline in parent, instead of hierarchically
  #[doc(alias = "UIMenuOptionsDisplayInline")]
  displayInline = 1 << 0
  # Indicates whether the menu should be rendered with a destructive appearance in its parent
  #[doc(alias = "UIMenuOptionsDestructive")]
  destructive = 1 << 1
  # Indicates whether the menu (and any submenus) should only allow a single "on" menu item.
  #[doc(alias = "UIMenuOptionsSingleSelection")]
  singleSelection = 1 << 5
  # Indicates that this menu should be rendered as a palette.
  #[doc(alias = "UIMenuOptionsDisplayAsPalette")]
  displayAsPalette = 1 << 7
