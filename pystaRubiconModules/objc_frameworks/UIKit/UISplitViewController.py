from enum import IntEnum


class UISplitViewControllerBackgroundStyle(IntEnum):
  # [UISplitViewController.rs - source](https://docs.rs/objc2-ui-kit/latest/src/objc2_ui_kit/generated/UISplitViewController.rs.html#74)
  #[doc(alias = "UISplitViewControllerBackgroundStyleNone")]
  none = 0
  #[doc(alias = "UISplitViewControllerBackgroundStyleSidebar")]
  sidebar = 1
