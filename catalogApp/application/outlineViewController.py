if __name__ == '__main__':
  try:  # bootstrap for boilerplate to configure local modules
    import bootstrap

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

import ctypes
import weakref
from enum import Enum

from pyrubicon.objc import (
  ObjCClass,
  ObjCInstance,
  ObjCProtocol,
  objc_method,
  objc_property,
  NSObject,
)  # api
from pyrubicon.objc import (
  send_super,
  objc_id,
)  # runtime

from objc_frameworks.Foundation import NSStringFromClass
from objc_frameworks.UIKit import (
  UIViewAutoresizing,  # .UIView
  UICollectionLayoutListAppearance,  # .UICollectionLayoutList
  UIFontTextStyle,  # .UIFontDescriptor
  UICellAccessoryOutlineDisclosureStyle,  # .UICellAccessory
  UIUserInterfaceSizeClass,  # .UIInterface
  UISplitViewControllerBackgroundStyle,  # .UISplitViewController
  UIUserInterfaceIdiom,  # .UIDevice
)

from rbedge.extension import extension_of

from py_utils.localizableStrings import localizedString

# --- import controllers
ButtonViewController = 'ButtonViewController'
MenuButtonViewController = 'MenuButtonViewController'
PointerInteractionButtonViewController = 'PointerInteractionButtonViewController'
DefaultPageControlViewController = 'DefaultPageControlViewController'
CustomPageControlViewController = 'CustomPageControlViewController'
DefaultSearchBarViewController = 'DefaultSearchBarViewController'
CustomSearchBarViewController = 'CustomSearchBarViewController'
SegmentedControlViewController = 'SegmentedControlViewController'
SliderViewController = 'SliderViewController'
SwitchViewController = 'SwitchViewController'
TextFieldViewController = 'TextFieldViewController'
StepperViewController = 'StepperViewController'
DatePickerController = 'DatePickerController'
ColorPickerViewController = 'ColorPickerViewController'
FontPickerViewController = 'FontPickerViewController'
ImagePickerViewController = 'ImagePickerViewController'
PickerViewController = 'PickerViewController'
ActivityIndicatorViewController = 'ActivityIndicatorViewController'
AlertControllerViewController = 'AlertControllerViewController'
TextViewController = 'TextViewController'
ImageViewController = 'ImageViewController'
SymbolViewController = 'SymbolViewController'
ProgressViewController = 'ProgressViewController'
StackViewController = 'StackViewController'
DefaultToolbarViewController = 'DefaultToolbarViewController'
TintedToolbarViewController = 'TintedToolbarViewController'
CustomToolbarViewController = 'CustomToolbarViewController'
VisualEffectViewController = 'VisualEffectViewController'
WebViewController = 'WebViewController'

from rbedge import pdbr

__all__: list[str] = [
  'OutlineViewController',
]

UIViewController = ObjCClass('UIViewController')
UIColor = ObjCClass('UIColor')
UIFont = ObjCClass('UIFont')
UIImage = ObjCClass('UIImage')

UICollectionView = ObjCClass('UICollectionView')
UICollectionViewDelegate = ObjCProtocol('UICollectionViewDelegate')
# --- configureCollectionView
UICollectionLayoutListConfiguration = ObjCClass(
  'UICollectionLayoutListConfiguration')
UICollectionViewCompositionalLayout = ObjCClass(
  'UICollectionViewCompositionalLayout')
# --- configureDataSource
UICollectionViewCellRegistration = ObjCClass(
  'UICollectionViewCellRegistration')
UICollectionViewListCell = ObjCClass('UICollectionViewListCell')
UICollectionViewDiffableDataSource = ObjCClass(
  'UICollectionViewDiffableDataSource')
UICellAccessoryDisclosureIndicator = ObjCClass(
  'UICellAccessoryDisclosureIndicator')
UICellAccessoryOutlineDisclosure = ObjCClass(
  'UICellAccessoryOutlineDisclosure')
UIBackgroundConfiguration = ObjCClass('UIBackgroundConfiguration')
# --- initialSnapshot
NSDiffableDataSourceSectionSnapshot = ObjCClass(
  'NSDiffableDataSourceSectionSnapshot')


class Section(Enum):
  main = 0


class OutlineItem(NSObject):

  # todo: `hash(into hasher: inout Hasher)` 実装しない
  title: ObjCInstance | str = objc_property()
  imageName: ObjCInstance | str | None = objc_property()
  storyboardName: ObjCInstance | str | None = objc_property()
  subitems: ObjCInstance | list | None = objc_property()

  @objc_method
  def dealloc(self) -> None:
    # xxx: 呼ばない-> `send_super(__class__, self, 'dealloc')`
    #print(f'\t\t- {NSStringFromClass(__class__)}: dealloc')
    pass

  @objc_method
  def initWithTitle_imageName_storyboardName_subitems_(
    self,
    title,
    imageName,
    storyboardName,
    subitems,
  ) -> ObjCInstance:
    self = ObjCInstance(send_super(
      __class__,
      self,
      'init',
      restype=objc_id,
    ))
    #print(f'\t{NSStringFromClass(__class__)}: initWithTitle_imageName_storyboardName_subitems_')
    if self is None:
      return

    self.title = title
    self.imageName = imageName
    self.storyboardName = storyboardName
    self.subitems = subitems

    return self


# todo: `extension` するか要検討
class OutlineViewController(UIViewController):

  dataSource: UICollectionViewDiffableDataSource = objc_property()
  outlineCollectionView: UICollectionView = objc_property()
  menuItems: ObjCInstance | list = objc_property()

  @objc_method
  def dealloc(self) -> None:
    # xxx: 呼ばない-> `send_super(__class__, self, 'dealloc')`
    print(f'\t- {NSStringFromClass(__class__)}: dealloc')
    pass

  @objc_method
  def initWithNibName_bundle_(
    self,
    nibNameOrNil,
    nibBundleOrNil,
  ) -> ObjCInstance:

    super_args = [
      nibNameOrNil,
      nibBundleOrNil,
    ]
    super_argtypes = [
      objc_id,
      objc_id,
    ]

    self = ObjCInstance(
      send_super(
        __class__,
        self,
        'initWithNibName:bundle:',
        *super_args,
        restype=objc_id,
        argtypes=super_argtypes,
      ))
    #print(f'\t{NSStringFromClass(__class__)}: initWithNibName_bundle_')
    if self is None:
      return None

    self.menuItems = []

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
    print(f'\t{NSStringFromClass(__class__)}: viewDidLoad')
    # --- Navigation
    self.navigationItem.title = NSStringFromClass(__class__)

    self.configureMenuItems()  # todo: 先に実行
    # --- collectionView
    self.configureCollectionView()
    self.configureDataSource()

    # Mac用のメインビューコントローラーに半透明の背景を追加
    if (splitViewController := self.splitViewController) is not None:
      splitViewController.primaryBackgroundStyle = UISplitViewControllerBackgroundStyle.sidebar

    try:
      _bg_color = UIColor.clearColor()
    except TypeError as e:
      _bg_color = UIColor.clearColor
    finally:
      self.view.backgroundColor = _bg_color

    # Listen for when the split view controller is expanded or collapsed for iPad multi-tasking,
    # and on device rotate (iPhones that support regular size class).
    #NotificationCenter.default.addObserver

    if (navigationController := self.navigationController
        ).traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.mac:
      navigationController.navigationBar.isHidden = True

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
    #pdbr.state(self.outlineCollectionView)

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
    print(f'\t{NSStringFromClass(__class__)}: viewDidDisappear_')

  @objc_method
  def didReceiveMemoryWarning(self) -> None:
    send_super(
      __class__,
      self,
      'didReceiveMemoryWarning',
      restype=None,
    )
    print(f'\t{NSStringFromClass(__class__)}: didReceiveMemoryWarning')

  # データソースを再読み込みすると、開示インジケーターが変更される必要があります(セル上の「プッシュ」と「表示」の切り替え)。
  @objc_method
  def showDetailTargetChangeObserved(self) -> None:
    # xxx: 未検証
    snapshot = self.dataSource.snapshot()
    snapshot.reloadItemsWithIdentifiers_(self.menuItems)
    self.dataSource.applySnapshot(
      snapshot,
      animatingDifferences=False,
    )

  @objc_method
  def configureMenuItems(self) -> None:

    def controls_outline_item() -> OutlineItem:
      # UIButtonのグループ化対象を決定します
      buttonItems = [
        OutlineItem.alloc().initWithTitle(
          localizedString('ButtonsTitle'),
          imageName='rectangle',
          storyboardName=ButtonViewController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('MenuButtonsTitle'),
          imageName='list.bullet.rectangle',
          storyboardName=MenuButtonViewController,
          subitems=None,
        ),
      ]

      # iPadでは、UIButtonsに対してUIPointerInteractionが適用されます
      if self.navigationController.traitCollection.userInterfaceIdiom == UIUserInterfaceIdiom.pad:
        # xxx: `buttonItems.append(contentsOf:` と、`ontrolsSubItems.append(` の違いはなんだ？
        buttonItems.extend([
          OutlineItem.alloc().initWithTitle(
            localizedString('PointerInteractionButtonsTitle'),
            imageName='rcursorarrow.rays',
            storyboardName=PointerInteractionButtonViewController,
            subitems=None,
          ),
        ])

      controlsSubItems = [
        OutlineItem.alloc().initWithTitle(
          localizedString('ButtonsTitle'),
          imageName='rectangle.on.rectangle',
          storyboardName=None,
          subitems=buttonItems,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('PageControlTitle'),
          imageName='photo.on.rectangle',
          storyboardName=None,
          subitems=[
            OutlineItem.alloc().initWithTitle(
              localizedString('DefaultPageControlTitle'),
              imageName=None,
              storyboardName=DefaultPageControlViewController,
              subitems=None,
            ),
            OutlineItem.alloc().initWithTitle(
              localizedString('CustomPageControlTitle'),
              imageName=None,
              storyboardName=CustomPageControlViewController,
              subitems=None,
            ),
          ],
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('SearchBarsTitle'),
          imageName='magnifyingglass',
          storyboardName=None,
          subitems=[
            OutlineItem.alloc().initWithTitle(
              localizedString('DefaultSearchBarTitle'),
              imageName=None,
              storyboardName=DefaultSearchBarViewController,
              subitems=None,
            ),
            OutlineItem.alloc().initWithTitle(
              localizedString('CustomSearchBarTitle'),
              imageName=None,
              storyboardName=CustomSearchBarViewController,
              subitems=None,
            ),
          ],
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('SegmentedControlsTitle'),
          imageName='square.split.3x1',
          storyboardName=SegmentedControlViewController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('SlidersTitle'),
          imageName=None,
          storyboardName=SliderViewController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('SwitchesTitle'),
          imageName=None,
          storyboardName=SwitchViewController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('TextFieldsTitle'),
          imageName=None,
          storyboardName=TextFieldViewController,
          subitems=None,
        ),
      ]

      if self.traitCollection.userInterfaceIdiom != UIUserInterfaceIdiom.mac:
        # Mac Catalyst アプリを Mac スタイルで実行する場合、UIStepper クラスはサポートされていません
        stepperItem = OutlineItem.alloc().initWithTitle(
          localizedString('SteppersTitle'),
          imageName=None,
          storyboardName=StepperViewController,
          subitems=None,
        )
        controlsSubItems.append(stepperItem)

      return OutlineItem.alloc().initWithTitle(
        localizedString('Controls'),
        imageName='slider.horizontal.3',
        storyboardName=None,
        subitems=controlsSubItems,
      )

    def pickers_outline_item() -> OutlineItem:
      pickerSubItems = [
        OutlineItem.alloc().initWithTitle(
          localizedString('DatePickerTitle'),
          imageName=None,
          storyboardName=DatePickerController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('ColorPickerTitle'),
          imageName=None,
          storyboardName=ColorPickerViewController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('FontPickerTitle'),
          imageName=None,
          storyboardName=FontPickerViewController,
          subitems=None,
        ),
        OutlineItem.alloc().initWithTitle(
          localizedString('ImagePickerTitle'),
          imageName=None,
          storyboardName=ImagePickerViewController,
          subitems=None,
        ),
      ]

      if self.traitCollection.userInterfaceIdiom != UIUserInterfaceIdiom.mac:
        # Mac Catalyst アプリを Mac スタイルで実行する場合、UIPickerView クラスはサポートされていません
        # macOSでピッカーを使用するには、changesSelectionAsPrimaryAction を「true」に設定した UIButton を使用します
        pickerViewItem = OutlineItem.alloc().initWithTitle(
          localizedString('PickerViewTitle'),
          imageName=None,
          storyboardName=PickerViewController,
          subitems=None,
        )
        pickerSubItems.append(pickerViewItem)

      return OutlineItem.alloc().initWithTitle(
        localizedString('Pickers'),
        imageName='list.bullet',
        storyboardName=None,
        subitems=pickerSubItems,
      )

    def views_outline_item() -> OutlineItem:
      return OutlineItem.alloc().initWithTitle(
        'Views',
        imageName='rectangle.stack.person.crop',
        storyboardName=None,
        subitems=[
          OutlineItem.alloc().initWithTitle(
            localizedString('ActivityIndicatorsTitle'),
            imageName=None,
            storyboardName=ActivityIndicatorViewController,
            subitems=None,
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('AlertControllersTitle'),
            imageName=None,
            storyboardName=AlertControllerViewController,
            subitems=None,
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('TextViewTitle'),
            imageName=None,
            storyboardName=TextViewController,
            subitems=None,
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('ImagesTitle'),
            imageName='photo',
            storyboardName=None,
            subitems=[
              OutlineItem.alloc().initWithTitle(
                localizedString('ImageViewTitle'),
                imageName=None,
                storyboardName=ImageViewController,
                subitems=None,
              ),
              OutlineItem.alloc().initWithTitle(
                localizedString('SymbolsTitle'),
                imageName=None,
                storyboardName=SymbolViewController,
                subitems=None,
              ),
            ],
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('ProgressViewsTitle'),
            imageName=None,
            storyboardName=ProgressViewController,
            subitems=None,
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('StackViewsTitle'),
            imageName=None,
            storyboardName=StackViewController,
            subitems=None,
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('ToolbarsTitle'),
            imageName='hammer',
            storyboardName=None,
            subitems=[
              OutlineItem.alloc().initWithTitle(
                localizedString('DefaultToolBarTitle'),
                imageName=None,
                storyboardName=DefaultToolbarViewController,
                subitems=None,
              ),
              OutlineItem.alloc().initWithTitle(
                localizedString('TintedToolbarTitle'),
                imageName=None,
                storyboardName=TintedToolbarViewController,
                subitems=None,
              ),
              OutlineItem.alloc().initWithTitle(
                localizedString('CustomToolbarBarTitle'),
                imageName=None,
                storyboardName=CustomToolbarViewController,
                subitems=None,
              ),
            ],
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('VisualEffectTitle'),
            imageName=None,
            storyboardName=VisualEffectViewController,
            subitems=None,
          ),
          OutlineItem.alloc().initWithTitle(
            localizedString('WebViewTitle'),
            imageName=None,
            storyboardName=WebViewController,
            subitems=None,
          ),
        ],
      )

    controlsOutlineItem = controls_outline_item()
    viewsOutlineItem = views_outline_item()
    pickersOutlineItem = pickers_outline_item()

    self.menuItems = [
      controlsOutlineItem,
      viewsOutlineItem,
      pickersOutlineItem,
    ]


# MARK: - UICollectionViewDiffableDataSource
@extension_of(OutlineViewController)
class ExtensionUICollectionViewDiffableDataSource:

  @objc_method
  def configureCollectionView(self) -> None:
    collectionView = UICollectionView.alloc().initWithFrame(
      self.view.bounds,
      collectionViewLayout=self.generateLayout(),
    )
    self.view.addSubview_(collectionView)
    autoresizingMask = UIViewAutoresizing.flexibleWidth | UIViewAutoresizing.flexibleHeight
    collectionView.autoresizingMask = autoresizingMask

    self.outlineCollectionView = collectionView

  @objc_method
  def configureDataSource(self) -> None:
    # todo: `__weak typeof(self) weakSelf = self;` 相当
    weak_self = weakref.ref(self)

    # --- Block
    def containerCellRegistrationHandler(
      cell_ptr: objc_id,
      indexPath_ptr: objc_id,
      menuItem_ptr: objc_id,
    ) -> None:
      cell = ObjCInstance(cell_ptr)
      indexPath = ObjCInstance(indexPath_ptr)
      menuItem = ObjCInstance(menuItem_ptr)

      contentConfiguration = cell.defaultContentConfiguration()
      contentConfiguration.text = menuItem.title

      if (image := menuItem.imageName) is not None:
        contentConfiguration.image = UIImage.systemImageNamed_(image)

      contentConfiguration.textProperties.font = UIFont.preferredFontForTextStyle_(
        UIFontTextStyle.headline)
      cell.contentConfiguration = contentConfiguration

      disclosureOptions = UICellAccessoryOutlineDisclosureStyle.header

      outlineDisclosure = UICellAccessoryOutlineDisclosure.new()
      outlineDisclosure.setStyle_(disclosureOptions)
      cell.accessories = [
        outlineDisclosure,
      ]

      background = UIBackgroundConfiguration.clearConfiguration()
      cell.backgroundConfiguration = background

    def cellRegistrationHandler(
      cell_ptr: objc_id,
      indexPath_ptr: objc_id,
      menuItem_ptr: objc_id,
    ) -> None:
      cell = ObjCInstance(cell_ptr)
      indexPath = ObjCInstance(indexPath_ptr)
      menuItem = ObjCInstance(menuItem_ptr)

      contentConfiguration = cell.defaultContentConfiguration()
      contentConfiguration.text = menuItem.title

      if (image := menuItem.imageName) is not None:
        contentConfiguration.image = UIImage.systemImageNamed_(image)

      cell.contentConfiguration = contentConfiguration

      background = UIBackgroundConfiguration.clearConfiguration()
      cell.backgroundConfiguration = background

      if (strong_self := weak_self()) is None:
        return

      cell.accessories = [] if strong_self.splitViewWantsToShowDetail() else [
        UICellAccessoryDisclosureIndicator.new()
      ]

    def dataSourceCellProvider(
      collectionView_ptr: objc_id,
      indexPath_ptr: objc_id,
      item_ptr: objc_id,
    ) -> objc_id:
      collectionView = ObjCInstance(collectionView_ptr)
      indexPath = ObjCInstance(indexPath_ptr)
      item = ObjCInstance(item_ptr)

      # セルを返す
      cell: UICollectionViewListCell | None = None
      if item.subitems is None:
        cell = collectionView.dequeueConfiguredReusableCellWithRegistration(
          cellRegistration,
          forIndexPath=indexPath,
          item=item,
        )
      else:
        cell = collectionView.dequeueConfiguredReusableCellWithRegistration(
          containerCellRegistration,
          forIndexPath=indexPath,
          item=item,
        )
      return cell.ptr.value  # todo: `objc_id` を返すBlock 処理

    containerCellRegistration = UICollectionViewCellRegistration.registrationWithCellClass(
      UICollectionViewListCell,
      configurationHandler=containerCellRegistrationHandler,
    )
    cellRegistration = UICollectionViewCellRegistration.registrationWithCellClass(
      UICollectionViewListCell,
      configurationHandler=cellRegistrationHandler,
    )

    self.dataSource = UICollectionViewDiffableDataSource.alloc(
    ).initWithCollectionView(
      self.outlineCollectionView,
      cellProvider=dataSourceCellProvider,
    )

    # 初期データを読み込みます
    snapshot = self.initialSnapshot()

    self.dataSource.applySnapshot(
      snapshot,
      toSection=Section.main,
      animatingDifferences=False,
    )

  @objc_method
  def generateLayout(self) -> ObjCInstance:
    appearance = UICollectionLayoutListAppearance.sidebar
    listConfiguration = UICollectionLayoutListConfiguration.alloc(
    ).initWithAppearance_(appearance)
    layout = UICollectionViewCompositionalLayout.layoutWithListConfiguration_(
      listConfiguration)
    return layout

  @objc_method
  def initialSnapshot(self) -> ObjCInstance:
    snapshot = NSDiffableDataSourceSectionSnapshot.new()

    def addItems_toParent_(
      menuItems: list[OutlineItem],
      parent: OutlineItem | None,
    ) -> None:
      snapshot.appendItems_intoParentItem_(menuItems, parent)
      for menuItem in menuItems:
        if menuItem.subitems is not None:
          addItems_toParent_(menuItem.subitems, menuItem)

    addItems_toParent_(self.menuItems, None)

    return snapshot


# MARK: - UICollectionViewDelegate
@extension_of(
  OutlineViewController,
  protocols=[
    UICollectionViewDelegate,
  ],
)
class ExtensionUICollectionViewDelegate:

  @objc_method
  def splitViewWantsToShowDetail(self) -> bool:
    if (splitViewController := self.splitViewController) is not None:
      return splitViewController.traitCollection.horizontalSizeClass == UIUserInterfaceSizeClass.regular
    else:
      return False


def main() -> None:

  from rbedge.app import App
  from objc_frameworks.UIKit import UIModalPresentationStyle

  #main_vc = OutlineViewController.alloc().initWithNibName_bundle_(None, None)
  main_vc = OutlineViewController.new()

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

