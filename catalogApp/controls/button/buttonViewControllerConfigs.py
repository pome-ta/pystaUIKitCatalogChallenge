"""
See the LICENSE.txt file for this sample’s licensing information.

Abstract:
Configuration functions for all the UIButtons found in ButtonViewController.
> ButtonViewController 内にあるすべての UIButtons に対する設定関数。

"""

from pyrubicon.objc import (
  Block,
  ObjCClass,
  ObjCInstance,
  objc_method,
)  # api
from pyrubicon.objc import objc_id, SEL  # runtime

from objc_frameworks.UIKit import (
  UIControlEvents,  # .UIControl
  UIControlState,
  UIUserInterfaceIdiom,  # .UIDevice
  UIBehavioralStyle,  # .UIBehavioralStyle
  UIButtonConfigurationSize,  # .UIButtonConfiguration
  UIButtonConfigurationCornerStyle,
)

from py_utils.localizableStrings import localizedString

from rbedge import pdbr

__all__: list[str] = [
  'ButtonViewControllerConfigs',
]

UIButtonConfiguration = ObjCClass('UIButtonConfiguration')

UIColor = ObjCClass('UIColor')
UIImage = ObjCClass('UIImage')

UIAction = ObjCClass('UIAction')


class ButtonViewControllerConfigs:

  @objc_method
  def configureSystemTextButton_(self, button) -> None:
    # todo: 冗長的に記載、差し替えを容易にしたい為
    title = localizedString('Button')
    state = UIControlState.normal
    button.setTitle_forState_(title, state)

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureSystemDetailDisclosureButton_(self, button) -> None:
    # ここで特に設定すべきことはありません。すべてstoryboard で済んでいます
    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureSystemContactAddButton_(self, button) -> None:
    # ここで特に設定すべきことはありません。すべてstoryboard で済んでいます
    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureCloseButton_(self, button) -> None:
    # ここで特に設定すべきことはありません。すべてstoryboard で済んでいます
    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureStyleGrayButton_(self, button) -> None:
    # ここで特に設定すべきことはありません。すべてstoryboard で済んでいます
    config = UIButtonConfiguration.grayButtonConfiguration()
    title = localizedString('Button')
    config.title = title
    button.configuration = config

    # todo: title を直接`config` で指定してみる
    #state = UIControlState.normal
    #button.setTitle_forState_(title, state)

    # xxx: `toolTip` 挙動未確認
    button.toolTip = localizedString('GrayStyleButtonToolTipTitle')

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureStyleTintedButton_(self, button) -> None:
    # ここで特に設定すべきことはありません。すべてstoryboard で済んでいます
    config = UIButtonConfiguration.tintedButtonConfiguration()

    # iOSとmacOSで外観を統一するには:
    #   Mac Catalystで色調調整を機能させるには、UIBehavioralStyleを「.pad」として指定してください。
    #   macOS 12以降(Mac Catalyst 15.0以降)で利用可能です。
    #  iOSとmacOSで外観を統一する必要があるコントロールには、これを使用してください。
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    # 以下を実行すると、ボタンのタイトルが赤色になり、背景色がより薄い赤色になります
    config.baseBackgroundColor = UIColor.systemRedColor()
    config.baseForegroundColor = UIColor.systemRedColor()
    button.configuration = config

    title = localizedString('Button')
    state = UIControlState.normal
    button.setTitle_forState_(title, state)

    button.toolTip = localizedString('TintedStyleButtonToolTipTitle')

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureStyleFilledButton_(self, button) -> None:
    # ここで特に設定すべきことはありません。すべてstoryboard で済んでいます
    config = UIButtonConfiguration.filledButtonConfiguration()
    #config.background.backgroundColor = UIColor.systemRedColor()
    config.baseBackgroundColor = UIColor.systemRedColor()

    button.configuration = config

    title = localizedString('Button')
    state = UIControlState.normal
    button.setTitle_forState_(title, state)

    button.toolTip = localizedString('FilledStyleButtonToolTipTitle')

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # MARK: - Add To Cart Button
  # @available(iOS 15.0, *)
  @objc_method
  def addToCart_(self, action_ptr: objc_id) -> None:
    action = ObjCInstance(action_ptr)

    self.cartItemCount = 0 if self.cartItemCount.intValue > 0 else 12
    print(self.cartItemCount)

    if (button := action.sender).isKindOfClass_(UIButton):
      button.setNeedsUpdateConfiguration()

  # @available(iOS 15.0, *)
  @objc_method
  def configureAddToCartButton_(self, button) -> None:
    config = UIButtonConfiguration.filledButtonConfiguration()
    config.buttonSize = UIButtonConfigurationSize.large
    config.image = UIImage.systemImageNamed('cart.fill')
    config.title = 'Add to Cart'
    config.cornerStyle = UIButtonConfigurationCornerStyle.capsule
    config.baseBackgroundColor = UIColor.systemTealColor()
    button.configuration = config

    button.toolTip = ''  # The value will be determined in its delegate. > 値はデリゲート内で決定されます。
    # xxx: wip
    # button.toolTipInteraction.delegate = self
    button.addAction_forControlEvents_(
      UIAction.actionWithHandler_(Block(
        self.addToCart_,
        None,
        objc_id,
      )),
      UIControlEvents.touchUpInside,
    )

    button.changesSelectionAsPrimaryAction = True

  # MARK: - Button Actions
  @objc_method
  def buttonClicked_(self, sender) -> None:
    print(f'Button was clicked.\n\t└ {sender}')

  @objc_method
  def toggleButtonClicked_(self, sender) -> None:
    print(f'Toggle action:\n\t└ {sender}')

