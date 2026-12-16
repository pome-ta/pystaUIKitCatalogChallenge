"""
See the LICENSE.txt file for this sample’s licensing information.

Abstract:
Configuration functions for all the UIButtons found in ButtonViewController.
> ButtonViewController 内にあるすべての UIButtons に対する設定関数。

"""

from pyrubicon.objc import ObjCClass, objc_method  # api
from pyrubicon.objc import SEL  # runtime

from objc_frameworks.UIKit import UIControlEvents, UIControlState

from py_utils.localizableStrings import localizedString

#from rbedge import pdbr

__all__: list[str] = [
  'ButtonViewControllerConfigs',
]

UIButtonConfiguration = ObjCClass('UIButtonConfiguration')


class ButtonViewControllerConfigs:

  @objc_method
  def configureStyleGrayButton_(self, button) -> None:
    config = UIButtonConfiguration.grayButtonConfiguration()
    button.configuration = config

    title = localizedString('Button')
    state = UIControlState.normal
    button.setTitle_forState_(title, state)

    # xxx: `toolTip` 挙動未確認
    button.toolTip = localizedString('GrayStyleButtonToolTipTitle')

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureSystemContactAddButton_(self, button) -> None:
    button.addTarget(
      self,
      action=SEL('buttonClicked:'),
      forControlEvents=UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureSystemDetailDisclosureButton_(self, button) -> None:
    button.addTarget(
      self,
      action=SEL('buttonClicked:'),
      forControlEvents=UIControlEvents.touchUpInside,
    )

  # MARK: - Button Actions
  @objc_method
  def buttonClicked_(self, sender) -> None:
    print(f'Button was clicked.{sender}')

  @objc_method
  def toggleButtonClicked_(self, sender) -> None:
    print(f'Toggle action: {sender}')

