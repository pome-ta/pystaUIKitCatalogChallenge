if __name__ == '__main__':
  try:  # bootstrap for boilerplate to configure local modules
    import bootstrap  # noqa: F401

  except ModuleNotFoundError as e:
    if (_TARGET_NAME := e.name) != 'bootstrap':
      raise

    import pathlib as _pathlib, runpy as _runpy

    _runpy.run_path(
      next(
        filter(_pathlib.Path.is_file,
               (_dir / f'{_TARGET_NAME}.py'
                for _dir in _pathlib.Path(__file__).resolve().parents)),
        f'{_TARGET_NAME} not found'))
"""
See the LICENSE.txt file for this sample’s licensing information.

Abstract:
A view controller that demonstrates how to use `UIButton`.
 The buttons are created using storyboards, but each of the system buttons can be created in code by
 using the UIButton.init(type buttonType: UIButtonType) initializer.
 
 > `UIButton` の使用方法を示すビューコントローラです。
 > ボタンはストーリーボードを使用して作成されていますが、各システムボタンは UIButton.init(type buttonType: UIButtonType) イニシャライザを使用することで、コードから作成することもできます。
 
 
 See the UIButton interface for a comprehensive list of the various UIButtonType values.
 > さまざまな UIButtonType 値の包括的な一覧については、UIButton インターフェースを参照してください。

"""

import ctypes
from enum import Enum

from pyrubicon.objc import (
  ObjCClass,
  ObjCInstance,
  ObjCProtocol,
  objc_method,
  objc_property,
)  # api
from pyrubicon.objc import send_super, objc_id  # runtime
from pyrubicon.objc import NSInteger  # types  # use in Annotations

from objc_frameworks.Foundation import NSStringFromClass
from objc_frameworks.Foundation.NSProcessInfo import (
  NSOperatingSystemVersion,
  NSProcessInfo,
)
from objc_frameworks.UIKit import UIUserInterfaceIdiom  # .UIDevice

from rbedge.extension import add_extension

from application.baseTableViewController import BaseTableViewController
from application.caseElement import CaseElement
from controls.button.storyboard_buttonViewController import prototypes as test_prototypes
from py_utils.localizableStrings import localizedString

try:  # `-m` 実行
  from .buttonViewControllerConfigs import ButtonViewControllerConfigs
except ImportError:  # 単体実行
  from buttonViewControllerConfigs import ButtonViewControllerConfigs

from rbedge import pdbr

__all__: list[str] = [
  'ButtonViewController',
]

NSProcessInfo = ObjCClass('NSProcessInfo')

# todo: `if #available(iOS 15, *)`
is_available: bool = lambda majorVersion, minorVersion=0, patchVersion=0: NSProcessInfo.processInfo.isOperatingSystemAtLeastVersion_(
  NSOperatingSystemVersion(
    majorVersion,
    minorVersion,
    patchVersion,
  ))

UIToolTipInteractionDelegate = ObjCProtocol('UIToolTipInteractionDelegate')


# 各ボタンのテーブルビューセルに対するセル識別子
class ButtonKind(Enum):
  buttonSystem = 'buttonSystem'
  buttonDetailDisclosure = 'buttonDetailDisclosure'
  buttonSystemAddContact = 'buttonSystemAddContact'
  buttonClose = 'buttonClose'
  buttonStyleGray = 'buttonStyleGray'
  buttonStyleTinted = 'buttonStyleTinted'
  buttonStyleFilled = 'buttonStyleFilled'
  buttonCornerStyle = 'buttonCornerStyle'
  buttonToggle = 'buttonToggle'
  buttonTitleColor = 'buttonTitleColor'
  buttonImage = 'buttonImage'
  buttonAttrText = 'buttonAttrText'
  buttonSymbol = 'buttonSymbol'
  buttonLargeSymbol = 'buttonLargeSymbol'
  buttonTextSymbol = 'buttonTextSymbol'
  buttonSymbolText = 'buttonSymbolText'
  buttonMultiTitle = 'buttonMultiTitle'
  buttonBackground = 'buttonBackground'
  addToCartButton = 'addToCartButton'
  buttonUpdateActivityHandler = 'buttonUpdateActivityHandler'
  buttonUpdateHandler = 'buttonUpdateHandler'
  buttonImageUpdateHandler = 'buttonImageUpdateHandler'


@add_extension(ButtonViewControllerConfigs,
               protocols=[UIToolTipInteractionDelegate])
class ButtonViewController(BaseTableViewController):

  # MARK: - Properties
  # "Add to Cart" Button
  cartItemCount: NSInteger | int = objc_property(NSInteger)

  @objc_method
  def dealloc(self) -> None:
    # xxx: 呼ばない-> `send_super(__class__, self, 'dealloc')`
    print(f'\t- {NSStringFromClass(__class__)}: dealloc')
    pass

  @objc_method
  def initWithStyle_(self, style: NSInteger) -> ObjCInstance:
    self = ObjCInstance(
      send_super(
        __class__,
        self,
        'initWithStyle:',
        style,
        restype=objc_id,
        argtypes=[
          NSInteger,
        ],
      ))
    #print(f'\t{NSStringFromClass(__class__)}: initWithStyle_')
    if self is None:
      return None

    self.cartItemCount = 0

    return self

  @objc_method
  def loadView(self) -> None:
    send_super(
      __class__,
      self,
      'loadView',
      restype=None,
    )
    #print(f'\t{NSStringFromClass(__class__)}: loadView')

  @objc_method
  def viewDidLoad(self) -> None:
    send_super(
      __class__,
      self,
      'viewDidLoad',
      restype=None,
    )
    #print(f'\t{NSStringFromClass(__class__)}: viewDidLoad')
    # --- Navigation
    self.navigationItem.title = NSStringFromClass(__class__)

    # --- table: register
    [
      self.tableView.registerClass(
        prototype['cellClass'],
        forCellReuseIdentifier=prototype['identifier'],
      ) for prototype in test_prototypes
    ]

    # --- View
    self.testCells = list[CaseElement]()

    self.testCells.extend([
      CaseElement.alloc().initWithTitle(
        localizedString('DefaultTitle'),
        cellID=ButtonKind.buttonSystem.value,
        configHandlerName='configureSystemTextButton:',
      ),
      CaseElement.alloc().initWithTitle(
        localizedString('DetailDisclosureTitle'),
        cellID=ButtonKind.buttonDetailDisclosure.value,
        configHandlerName='configureSystemDetailDisclosureButton:',
      ),
      CaseElement.alloc().initWithTitle(
        localizedString('AddContactTitle'),
        cellID=ButtonKind.buttonSystemAddContact.value,
        configHandlerName='configureSystemContactAddButton:',
      ),
      CaseElement.alloc().initWithTitle(
        localizedString('CloseTitle'),
        cellID=ButtonKind.buttonClose.value,
        configHandlerName='configureCloseButton:',
      ),
    ])

    if is_available(15):
      # これらのボタンスタイルは、iOS 15以降で利用可能
      self.testCells.extend([
        CaseElement.alloc().initWithTitle(
          localizedString('GrayTitle'),
          cellID=ButtonKind.buttonStyleGray.value,
          configHandlerName='configureStyleGrayButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('TintedTitle'),
          cellID=ButtonKind.buttonStyleTinted.value,
          configHandlerName='configureStyleTintedButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('FilledTitle'),
          cellID=ButtonKind.buttonStyleFilled.value,
          configHandlerName='configureStyleFilledButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('CornerStyleTitle'),
          cellID=ButtonKind.buttonCornerStyle.value,
          configHandlerName='configureCornerStyleButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('ToggleTitle'),
          cellID=ButtonKind.buttonToggle.value,
          configHandlerName='configureToggleButton:',
        ),
      ])

    if self.traitCollection.userInterfaceIdiom != UIUserInterfaceIdiom.mac:
      # ボタンのタイトルに色が付くのはiOSのみです
      self.testCells.extend([
        CaseElement.alloc().initWithTitle(
          localizedString('ButtonColorTitle'),
          cellID=ButtonKind.buttonTitleColor.value,
          configHandlerName='configureTitleTextButton:',
        ),
      ])

    self.testCells.extend([
      CaseElement.alloc().initWithTitle(
        localizedString('ImageTitle'),
        cellID=ButtonKind.buttonImage.value,
        configHandlerName='configureImageButton:',
      ),
      CaseElement.alloc().initWithTitle(
        localizedString('AttributedStringTitle'),
        cellID=ButtonKind.buttonAttrText.value,
        configHandlerName='configureAttributedTextSystemButton:',
      ),
      CaseElement.alloc().initWithTitle(
        localizedString('SymbolTitle'),
        cellID=ButtonKind.buttonSymbol.value,
        configHandlerName='configureSymbolButton:',
      ),
    ])

    if is_available(15):
      # このケースでは、iOS 15以降で利用可能なUIButtonConfigurationを使用しています
      if self.traitCollection.userInterfaceIdiom != UIUserInterfaceIdiom.mac:
        # 大きな画像用の UIButtonConfiguration は、iOS でのみ利用可能です
        self.testCells.extend([
          CaseElement.alloc().initWithTitle(
            localizedString('LargeSymbolTitle'),
            cellID=ButtonKind.buttonLargeSymbol.value,
            configHandlerName='configureLargeSymbolButton:',
          ),
        ])

    if is_available(15):
      self.testCells.extend([
        CaseElement.alloc().initWithTitle(
          localizedString('StringSymbolTitle'),
          cellID=ButtonKind.buttonTextSymbol.value,
          configHandlerName='configureTextSymbolButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('SymbolStringTitle'),
          cellID=ButtonKind.buttonSymbolText.value,
          configHandlerName='configureSymbolTextButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('BackgroundTitle'),
          cellID=ButtonKind.buttonBackground.value,
          configHandlerName='configureBackgroundButton:',
        ),

        # マルチタイトルボタン：通常状態とハイライト状態のタイトル。setTitle(.highlighted) は iOS 15 以降で利用可能です
        CaseElement.alloc().initWithTitle(
          localizedString('MultiTitleTitle'),
          cellID=ButtonKind.buttonMultiTitle.value,
          configHandlerName='configureMultiTitleButton:',
        ),

        # `addToCartButton` に適用されたさまざまなボタンエフェクトは、iOS 15以降でのみ利用可能です
        CaseElement.alloc().initWithTitle(
          localizedString('AddToCartTitle'),
          cellID=ButtonKind.addToCartButton.value,
          configHandlerName='configureAddToCartButton:',
        ),

        # updateHandlers を持つ UIButtonConfiguration は、iOS 15 以降でのみ利用可能です
        CaseElement.alloc().initWithTitle(
          localizedString('UpdateActivityHandlerTitle'),
          cellID=ButtonKind.buttonUpdateActivityHandler.value,
          configHandlerName='configureUpdateActivityHandlerButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('UpdateHandlerTitle'),
          cellID=ButtonKind.buttonUpdateHandler.value,
          configHandlerName='configureUpdateHandlerButton:',
        ),
        CaseElement.alloc().initWithTitle(
          localizedString('UpdateImageHandlerTitle'),
          cellID=ButtonKind.buttonImageUpdateHandler.value,
          configHandlerName='configureUpdateImageHandlerButton:',
        ),
      ])
    '''
    # todo: 簡易テスト
    self.testCells = [
      CaseElement.alloc().initWithTitle(
        localizedString('AddToCartTitle'),
        cellID=ButtonKind.addToCartButton.value,
        configHandlerName='configureAddToCartButton:',
      ),
    ]
    '''

  @objc_method
  def viewWillAppear_(self, animated: bool) -> None:
    send_super(
      __class__,
      self,
      'viewWillAppear:',
      animated,
      restype=None,
      argtypes=[
        ctypes.c_bool,
      ],
    )
    #print(f'\t{NSStringFromClass(__class__)}: viewWillAppear_')

  @objc_method
  def viewDidAppear_(self, animated: bool) -> None:
    send_super(
      __class__,
      self,
      'viewDidAppear:',
      animated,
      restype=None,
      argtypes=[
        ctypes.c_bool,
      ],
    )
    #print(f'\t{NSStringFromClass(__class__)}: viewDidAppear_')

  @objc_method
  def viewWillDisappear_(self, animated: bool) -> None:
    send_super(
      __class__,
      self,
      'viewWillDisappear:',
      animated,
      restype=None,
      argtypes=[
        ctypes.c_bool,
      ],
    )
    #print(f'\t{NSStringFromClass(__class__)}: viewWillDisappear_')

  @objc_method
  def viewDidDisappear_(self, animated: bool) -> None:
    send_super(
      __class__,
      self,
      'viewDidDisappear:',
      animated,
      restype=None,
      argtypes=[
        ctypes.c_bool,
      ],
    )
    #print(f'\t{NSStringFromClass(__class__)}: viewDidDisappear_')
  @objc_method
  def didReceiveMemoryWarning(self) -> None:
    send_super(
      __class__,
      self,
      'didReceiveMemoryWarning',
      restype=None,
    )
    print(f'\t{NSStringFromClass(__class__)}: didReceiveMemoryWarning')


def main() -> None:

  from rbedge.app import App
  from objc_frameworks.UIKit import UIModalPresentationStyle, UITableViewStyle

  table_style = UITableViewStyle.grouped

  main_vc = ButtonViewController.alloc().initWithStyle_(table_style)

  #presentation_style = UIModalPresentationStyle.fullScreen
  presentation_style = UIModalPresentationStyle.pageSheet

  app = App.alloc().initWithViewController_(main_vc)
  app.presentWithStyle_(presentation_style)


if __name__ == '__main__':

  main()

  try:
    import gc
    gc.collect()
  except Exception as e:
    print('--- collect: error')
    print(f'{e}')

