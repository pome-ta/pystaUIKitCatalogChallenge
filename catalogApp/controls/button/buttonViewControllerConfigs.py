"""
See the LICENSE.txt file for this sample’s licensing information.

Abstract:
Configuration functions for all the UIButtons found in ButtonViewController.
> ButtonViewController 内にあるすべての UIButtons に対する設定関数。

"""

import weakref

from pyrubicon.objc import (
  at,
  Block,
  ObjCClass,
  ObjCInstance,
  objc_method,
)  # api
from pyrubicon.objc import objc_id, SEL  # runtime
from pyrubicon.objc import CGPoint  # types  # use in Annotations
from pyrubicon.objc.api import NSData

from objc_frameworks.UIKit import (
  UIControlEvents,  # .UIControl
  UIControlState,
  UIUserInterfaceIdiom,  # .UIDevice
  UIBehavioralStyle,  # .UIBehavioralStyle
  UIImageRenderingMode,  # .UIImage
  NSUnderlineStyle,  # .NSAttributedString
  UIFontTextStyle,  # .UIFontDescriptor
  UIImageSymbolScale,  # .UIImageSymbolConfiguration
  NSDirectionalRectEdge,  # .UIGeometry
  UIButtonConfigurationSize,  # .UIButtonConfiguration
  UIButtonConfigurationCornerStyle,
)
from objc_frameworks.Foundation import (
  NSAttributedStringKey,  # .NSAttributedString
)
from objc_frameworks.Foundation.NSProcessInfo import (
  NSOperatingSystemVersion,
  NSProcessInfo,
)

from rbedge.utils import nsurl

from py_utils.localizableStrings import localizedString
from py_utils.project_paths import upstream_resources_path

from rbedge import pdbr

__all__: list[str] = [
  'ButtonViewControllerConfigs',
]

NSProcessInfo = ObjCClass('NSProcessInfo')

# todo: `if #available(iOS 15, *)`
is_available: bool = lambda majorVersion, minorVersion=0, patchVersion=0: NSProcessInfo.processInfo.isOperatingSystemAtLeastVersion_(
  NSOperatingSystemVersion(
    majorVersion,
    minorVersion,
    patchVersion,
  ))

UIButtonConfiguration = ObjCClass('UIButtonConfiguration')
UIColor = ObjCClass('UIColor')
UIImage = ObjCClass('UIImage')
NSAttributedString = ObjCClass('NSAttributedString')
UIImageSymbolConfiguration = ObjCClass('UIImageSymbolConfiguration')
UIFont = ObjCClass('UIFont')
UIToolTipConfiguration = ObjCClass('UIToolTipConfiguration')
UIAction = ObjCClass('UIAction')
UIButton = ObjCClass('UIButton')  # use in Annotations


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
    button.configuration = config

    title = localizedString('Button')
    state = UIControlState.normal
    button.setTitle_forState_(title, state)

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

    try:
      systemRed = UIColor.systemRedColor()
    except TypeError as e:
      systemRed = UIColor.systemRedColor
    # 以下を実行すると、ボタンのタイトルが赤色になり、背景色がより薄い赤色になります
    config.baseBackgroundColor = systemRed
    config.baseForegroundColor = systemRed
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
    try:
      systemRed = UIColor.systemRedColor()
    except TypeError as e:
      systemRed = UIColor.systemRedColor

    config.baseBackgroundColor = systemRed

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

  # @available(iOS 15.0, *)
  @objc_method
  def configureCornerStyleButton_(self, button) -> None:
    # iOSとmacOSで外観を統一するには:
    #   Mac Catalystで色調調整を機能させるには、UIBehavioralStyleを「.pad」として指定してください。
    #   macOS 12以降(Mac Catalyst 15.0以降)で利用可能です。
    #  iOSとmacOSで外観を統一する必要があるコントロールには、これを使用してください。
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    config = UIButtonConfiguration.grayButtonConfiguration()
    config.cornerStyle = UIButtonConfigurationCornerStyle.capsule
    button.configuration = config

    title = localizedString('Button')
    state = UIControlState.normal
    button.setTitle_forState_(title, state)

    button.toolTip = localizedString('CapsuleStyleButtonToolTipTitle')

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureImageButton_(self, button) -> None:
    # コードでこのボタンを作成するには、`UIButton.init(type: .system)` を使用できます。
    # ボタンの画像の色をtint color に設定します。

    if (image := UIImage.systemImageNamed_('xmark')):
      renderingMode = UIImageRenderingMode.alwaysOriginal
      try:
        systemPurple = UIColor.systemPurpleColor()
      except TypeError as e:
        systemPurple = UIColor.systemPurpleColor
      imageButtonNormalImage = image.imageWithTintColor(
        systemPurple,
        renderingMode=renderingMode,
      )
      state = UIControlState.normal
      button.setImage_forState_(imageButtonNormalImage, state)

    # このボタンのタイトルは単なる画像であるため、アクセシビリティラベルを追加してください。
    button.accessibilityLabel = localizedString('X')
    if is_available(15):
      button.toolTip = localizedString('XButtonToolTipTitle')

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureAttributedTextSystemButton_(self, button) -> None:
    buttonTitle = localizedString('Button')

    # ボタンの通常状態のタイトルを設定します
    normalTitleAttributes = at({
      NSAttributedStringKey.strikethroughStyle:
      NSUnderlineStyle.single,
    })
    normalAttributedTitle = NSAttributedString.alloc().initWithString(
      buttonTitle,
      attributes=normalTitleAttributes,
    )

    normal = UIControlState.normal
    button.setAttributedTitle_forState_(
      normalAttributedTitle,
      normal,
    )

    try:
      systemGreen = UIColor.systemGreenColor()
    except TypeError as e:
      systemGreen = UIColor.systemGreenColor
    # ボタンのハイライト状態時のタイトルを設定します(なお、これは Mac Catalyst ではサポートされていません)
    highlightedTitleAttributes = at({
      NSAttributedStringKey.foregroundColor:
      systemGreen,
      NSAttributedStringKey.strikethroughStyle:
      NSUnderlineStyle.thick,
    })
    highlightedAttributedTitle = NSAttributedString.alloc().initWithString(
      buttonTitle,
      attributes=highlightedTitleAttributes,
    )

    highlighted = UIControlState.highlighted
    button.setAttributedTitle_forState_(
      highlightedAttributedTitle,
      highlighted,
    )
    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureSymbolButton_(self, button) -> None:
    buttonImage = UIImage.systemImageNamed_('person')

    if is_available(15):
      # iOS 15 では、UIButtonConfiguration を使用して画像を設定してください
      buttonConfig = UIButtonConfiguration.plainButtonConfiguration()
      buttonConfig.image = buttonImage
      button.configuration = buttonConfig
      button.toolTip = localizedString('PersonButtonToolTipTitle')
    else:
      button.setImage_forState_(buttonImage, UIControlState.normal)

    config = UIImageSymbolConfiguration.configurationWithTextStyle(
      UIFontTextStyle.body,
      scale=UIImageSymbolScale.large,
    )
    button.setPreferredSymbolConfiguration(
      config,
      forImageInState=UIControlState.normal,
    )
    # このボタンのタイトルは単なる画像であるため、アクセシビリティラベルを追加してください
    button.accessibilityLabel = localizedString('Person')
    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureLargeSymbolButton_(self, button) -> None:
    buttonImage = UIImage.systemImageNamed_('person')

    if is_available(15):
      # iOS 15 では、UIButtonConfiguration を使用してサイズを変更してください
      buttonConfig = UIButtonConfiguration.plainButtonConfiguration()
      buttonConfig.preferredSymbolConfigurationForImage = UIImageSymbolConfiguration.configurationWithTextStyle_(
        UIFontTextStyle.largeTitle)
      buttonConfig.image = buttonImage
      button.configuration = buttonConfig
    else:
      button.setImage_forState_(buttonImage, UIControlState.normal)

    # このボタンのタイトルは単なる画像であるため、アクセシビリティラベルを追加してください
    button.accessibilityLabel = localizedString('Person')
    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureSymbolTextButton_(self, button) -> None:
    # タイトルの左側に画像が入ったボタン
    buttonImage = UIImage.systemImageNamed_('person')

    if is_available(15):
      # UIButtonConfiguration を使用して画像を設定します。
      buttonConfig = UIButtonConfiguration.plainButtonConfiguration()
      # シンボル画像のサイズを、タイトルのフォントサイズに合わせて設定してください
      buttonConfig.preferredSymbolConfigurationForImage = UIImageSymbolConfiguration.configurationWithTextStyle_(
        UIFontTextStyle.body)
      buttonConfig.image = buttonImage

      button.configuration = buttonConfig
    else:
      button.setImage_forState_(buttonImage, UIControlState.normal)
      # シンボル画像のサイズを、タイトルのフォントサイズに合わせて設定してください
      config = UIImageSymbolConfiguration.configurationWithTextStyle(
        UIFontTextStyle.body,
        scale=UIImageSymbolScale.small,
      )
      button.setPreferredSymbolConfiguration(
        config,
        forImageInState=UIControlState.normal,
      )

    # ボタンのタイトルとフォントを設定します
    button.setTitle_forState_(localizedString('Person'), UIControlState.normal)
    button.titleLabel.font = UIFont.preferredFontForTextStyle_(
      UIFontTextStyle.body)

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureTextSymbolButton_(self, button) -> None:
    # タイトルの右側に画像付きのボタン
    buttonImage = UIImage.systemImageNamed_('person')

    if is_available(15):
      # UIButtonConfiguration を使用して画像を設定します
      buttonConfig = UIButtonConfiguration.plainButtonConfiguration()

      # シンボル画像のサイズを、タイトルのフォントサイズに合わせて設定してください
      buttonConfig.preferredSymbolConfigurationForImage = UIImageSymbolConfiguration.configurationWithTextStyle_(
        UIFontTextStyle.body)

      buttonConfig.image = buttonImage

      # 画像の位置をタイトルの右側に設定します
      # /** Mac Catalyst で画像の配置を機能させるには、UIBehavioralStyle を「.pad」として指定してください
      #   macOS 12 以降（Mac Catalyst 15.0 以降）で利用可能です
      #   iOS と macOS で同じ外観にする必要があるコントロールにこれを使用してください
      # */
      if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
        button.preferredBehavioralStyle = UIBehavioralStyle.pad
      buttonConfig.imagePlacement = NSDirectionalRectEdge.trailing

      button.configuration = buttonConfig

    # ボタンのタイトルとフォントを設定します
    button.setTitle_forState_(localizedString('Person'), UIControlState.normal)
    button.titleLabel.font = UIFont.preferredFontForTextStyle_(
      UIFontTextStyle.body)

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureMultiTitleButton_(self, button) -> None:
    # iOSとmacOSで外観を統一するには:
    #   Mac CatalystでsetTitle(.highlighted)を機能させるには、UIBehavioralStyleとして「.pad」を使用してください。
    #   macOS 12以降(Mac Catalyst 15.0以降)で利用可能です。
    #  iOSとmacOSで外観を統一する必要があるコントロールには、これを使用してください。
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    normal = UIControlState.normal
    highlighted = UIControlState.highlighted
    button.setTitle_forState_(localizedString('Button'), normal)
    button.setTitle_forState_(localizedString('Person'), highlighted)

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureToggleButton_(self, button) -> None:
    button.changesSelectionAsPrimaryAction = True  # これにより、ボタンのスタイルが「トグルボタン」になります

  @objc_method
  def configureTitleTextButton_(self, button) -> None:
    # Note: タイトルの色を変更できるのはiOSのみです
    try:
      normalColor = UIColor.systemGreenColor()
      highlightedColor = UIColor.systemRedColor()
    except TypeError as e:
      normalColor = UIColor.systemGreenColor
      highlightedColor = UIColor.systemRedColor

    normalState = UIControlState.normal
    highlightedState = UIControlState.highlighted

    button.setTitleColor_forState_(normalColor, normalState)
    button.setTitleColor_forState_(highlightedColor, highlightedState)

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  @objc_method
  def configureBackgroundButton_(self, button) -> None:
    # iOSとmacOSで外観を統一するには:
    #   Mac CatalystでsetBackgroundImageを機能させるには、UIBehavioralStyleを「.pad」として指定してください。
    #   macOS 12以降(Mac Catalyst 15.0以降)で利用可能です。
    #  iOSとmacOSで外観を統一する必要があるコントロールには、これを使用してください。
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    # todo: / ** `[NSBundle mainBundle]` で参照できないため、file path から直接読み込み
    def get_data(path_str: str) -> NSData:
      full_path = upstream_resources_path(path_str).absolute()
      return NSData.dataWithContentsOfURL_(nsurl(str(full_path)))

    displayScale = int(self.traitCollection.displayScale)

    normal_str = f'./UIKitCatalogCreatingAndCustomizingViewsAndControls/UIKitCatalog/Assets.xcassets/background.imageset/stepper_and_segment_background_{displayScale}x.png'
    highlighted_str = f'./UIKitCatalogCreatingAndCustomizingViewsAndControls/UIKitCatalog/Assets.xcassets/background_highlighted.imageset/stepper_and_segment_background_highlighted_{displayScale}x.png'
    disabled_str = f'./UIKitCatalogCreatingAndCustomizingViewsAndControls/UIKitCatalog/Assets.xcassets/background_disabled.imageset/stepper_and_segment_background_disabled_{displayScale}x.png'
    # todo: ここまで ** /

    button.setBackgroundImage_forState_(
      UIImage.alloc().initWithData(
        get_data(normal_str),
        scale=displayScale,
      ),
      UIControlState.normal,
    )

    button.setBackgroundImage_forState_(
      UIImage.alloc().initWithData(
        get_data(highlighted_str),
        scale=displayScale,
      ),
      UIControlState.highlighted,
    )

    button.setBackgroundImage_forState_(
      UIImage.alloc().initWithData(
        get_data(disabled_str),
        scale=displayScale,
      ),
      UIControlState.disabled,
    )

    button.addTarget_action_forControlEvents_(
      self,
      SEL('buttonClicked:'),
      UIControlEvents.touchUpInside,
    )

  #   このボタンに更新が必要な際、このハンドラが呼び出されます
  # @available(iOS 15.0, *)
  @objc_method
  def configureUpdateActivityHandlerButton_(self, button) -> None:

    def activityUpdateHandler(button_ptr: objc_id) -> None:
      """
      画像の代わりにアクティビティインジケーターを表示します。その配置は、`imagePlacement` プロパティによって制御されます
      """
      btn_obj = ObjCInstance(button_ptr)
      # まずは現在のボタンの設定から始めましょう。
      config = btn_obj.configuration
      config.showsActivityIndicator = False if btn_obj.isSelected() else True
      btn_obj.configuration = config

    buttonConfig = UIButtonConfiguration.plainButtonConfiguration()
    buttonConfig.image = UIImage.systemImageNamed_('tray')
    buttonConfig.preferredSymbolConfigurationForImage = UIImageSymbolConfiguration.configurationWithTextStyle_(
      UIFontTextStyle.body)
    button.configuration = buttonConfig

    # ボタンのタイトルとフォントを設定します
    button.setTitle_forState_(localizedString('Button'), UIControlState.normal)
    button.titleLabel.font = UIFont.preferredFontForTextStyle_(
      UIFontTextStyle.body)

    button.changesSelectionAsPrimaryAction = True  # これにより、トグル動作が有効になります
    # todo: `handler` を期待するので、`Block` 不要
    button.configurationUpdateHandler = activityUpdateHandler

    # このボタンのタイトルの横にアクティビティインジケーターを表示するには、iPadの動作を維持してください
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    button.addTarget_action_forControlEvents_(
      self,
      SEL('toggleButtonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureUpdateHandlerButton_(self, button) -> None:
    # これは、ボタンの更新が必要なときに呼び出されます
    def colorUpdateHandler(button_ptr: objc_id) -> None:

      try:
        systemPink = UIColor.systemPinkColor()
      except TypeError as e:
        systemPink = UIColor.systemPinkColor

      btn_obj = ObjCInstance(button_ptr)
      # todo: 直接代入だと変化がないので、再代入させる
      config = btn_obj.configuration
      config.baseBackgroundColor = systemPink.colorWithAlphaComponent_(
        0.4) if btn_obj.isSelected() else systemPink
      btn_obj.configuration = config

    buttonConfig = UIButtonConfiguration.filledButtonConfiguration()
    button.configuration = buttonConfig

    button.changesSelectionAsPrimaryAction = True  # これにより、トグル動作が有効になります
    button.configurationUpdateHandler = colorUpdateHandler

    # このボタンの視覚的なトグル状態で`baseBackgroundColor` を使用するには、iPadでの動作を維持してください
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    button.addTarget_action_forControlEvents_(
      self,
      SEL('toggleButtonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # @available(iOS 15.0, *)
  @objc_method
  def configureUpdateImageHandlerButton_(self, button) -> None:
    # これは、ボタンの更新が必要なときに呼び出されます
    def colorUpdateHandler(button_ptr: objc_id) -> None:
      btn_obj = ObjCInstance(button_ptr)
      # todo: 直接代入だと変化がないので、再代入させる
      config = btn_obj.configuration
      config.image = UIImage.systemImageNamed_(
        'cart.fill') if btn_obj.isSelected() else UIImage.systemImageNamed_(
          'cart')
      btn_obj.configuration = config

      btn_obj.toolTip = localizedString(
        'CartFilledButtonToolTipTitle') if btn_obj.isSelected(
        ) else localizedString('CartEmptyButtonToolTipTitle')

    buttonConfig = UIButtonConfiguration.plainButtonConfiguration()
    buttonConfig.image = UIImage.systemImageNamed_('cart')
    buttonConfig.preferredSymbolConfigurationForImage = UIImageSymbolConfiguration.configurationWithTextStyle_(
      UIFontTextStyle.largeTitle)
    button.configuration = buttonConfig

    button.changesSelectionAsPrimaryAction = True  # # これにより、トグル動作が有効になります
    button.configurationUpdateHandler = colorUpdateHandler

    # このボタンが、`updateHandler` を使用して視覚的なトグル状態に応じてアイコンを変更するようにするには、iPad での動作を維持してください
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    button.setTitle_forState_('', UIControlState.normal)  # タイトルはなく、画像のみです
    # button.isSelected = False  # todo: 落ちる？
    button.setSelected_(False)

    button.addTarget_action_forControlEvents_(
      self,
      SEL('toggleButtonClicked:'),
      UIControlEvents.touchUpInside,
    )

  # MARK: - Add To Cart Button
  # @available(iOS 15.0, *)
  def toolTipInteraction_configurationAtPoint_(
    self,
    interaction,
    point: CGPoint,
  ) -> ObjCInstance:
    # wip: toolTip 検証
    resultString = f'{self.cartItemCount} items'
    return UIToolTipConfiguration.configurationWithToolTip_(resultString)

  # @available(iOS 15.0, *)
  @objc_method
  def addToCart_(self, action: ObjCInstance) -> None:
    self.cartItemCount = 0 if self.cartItemCount > 0 else 12
    if (button := action.sender).isKindOfClass_(UIButton):
      button.setNeedsUpdateConfiguration()

  # @available(iOS 15.0, *)
  @objc_method
  def configureAddToCartButton_(self, button) -> None:
    # todo: `[unowned self] button` 対応
    weak_self = weakref.ref(self)

    config = UIButtonConfiguration.filledButtonConfiguration()
    config.buttonSize = UIButtonConfigurationSize.large
    config.image = UIImage.systemImageNamed_('cart.fill')
    config.title = 'Add to Cart'
    config.cornerStyle = UIButtonConfigurationCornerStyle.capsule

    try:
      systemTeal = UIColor.systemTealColor()
    except TypeError as e:
      systemTeal = UIColor.systemTealColor

    config.baseBackgroundColor = systemTeal
    button.configuration = config

    button.toolTip = ''  # The value will be determined in its delegate. > 値はデリゲート内で決定されます。

    # wip: toolTip 検証
    #button.toolTipInteraction.delegate = self

    def actionHandler(action) -> None:
      if (strong_self := weak_self()) is None:
        return
      # todo: `self` (`@objc_method`) 経由なので、`lambda` で`ObjCInstance` へキャストしてから渡す
      strong_self.addToCart_(ObjCInstance(action))

    button.addAction_forControlEvents_(
      UIAction.actionWithHandler_(Block(actionHandler, None, objc_id)),
      UIControlEvents.touchUpInside,
    )

    # このボタンにサブタイトルや大きなサイズを含めるには、動作スタイルを「.pad」に設定する必要があります
    if self.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      button.preferredBehavioralStyle = UIBehavioralStyle.pad

    button.changesSelectionAsPrimaryAction = True  # これにより、トグル動作が有効になります。

    # このボタンに更新が必要な際、このハンドラが呼び出されます
    def configurationUpdateHandler(button_ptr: objc_id) -> None:
      if (strong_self := weak_self()) is None:
        return
      btn_obj = ObjCInstance(button_ptr)
      # まずは現在のボタンの設定から始めましょう
      newConfig = btn_obj.configuration

      if btn_obj.isSelected():
        # ボタンがクリックまたはタップされました
        newConfig.image = UIImage.systemImageNamed_(
          'cart.fill.badge.plus'
        ) if strong_self.cartItemCount > 0 else UIImage.systemImageNamed_(
          'cart.badge.plus')
        # `UIKitCatalogCreatingAndCustomizingViewsAndControls/UIKitCatalog/UIKitCatalog/Base.lproj/Localizable.stringsdict` は一旦読まない
        resultString = f'{strong_self.cartItemCount} items'
        newConfig.subtitle = resultString
      else:
        # ボタンがハイライト表示（押下）されたら、一時的な画像と字幕を表示します
        newConfig.image = UIImage.systemImageNamed_('cart.fill')
        newConfig.subtitle = ''

      newConfig.imagePadding = 8  # アイコンとボタンのタイトルの間のスペースをもう少し広げてください
      # Note: タイトルとサブタイトルの間の余白を変更するには、`titlePadding` を設定してください。
      # Note: ボタンの周囲の余白を変更するには、`contentInsets` を設定します
      btn_obj.configuration = newConfig

    button.configurationUpdateHandler = configurationUpdateHandler

  # MARK: - Button Actions
  @objc_method
  def buttonClicked_(self, sender) -> None:
    print(f'Button was clicked.\n\t└ {sender}')

  @objc_method
  def toggleButtonClicked_(self, sender) -> None:
    print(f'Toggle action:\n\t└ {sender}')

