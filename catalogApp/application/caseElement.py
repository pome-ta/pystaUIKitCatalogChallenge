"""
See the LICENSE.txt file for this sample’s licensing information.

Abstract:
Test case element that serves our UITableViewCells.
> UITableViewCells を扱うテストケース要素。
"""

from pyrubicon.objc import (
  NSObject,
  ObjCInstance,
  objc_method,
  objc_property,
)  # api
from pyrubicon.objc import (
  objc_id,
  send_super,
)  # runtime
from pyrubicon.objc.api import NSString  # use in Annotations

from objc_frameworks.Foundation import NSStringFromClass

#from rbedge import pdbr

__all__: list[str] = [
  'CaseElement',
]


class CaseElement(NSObject):

  # セルの表示タイトル(表のセクション見出し)
  title: ObjCInstance | NSString | str = objc_property()
  # nib ファイル内でセルを検索するための、テーブルビューセルの識別子
  cellID: ObjCInstance | NSString | str = objc_property()
  # セルのサブビューを設定するための設定ハンドラ（は、面倒なのでハンドラ名の文字列）
  configHandlerName: ObjCInstance | NSString | str = objc_property()

  @objc_method
  def dealloc(self) -> None:
    # xxx: 呼ばない-> `send_super(__class__, self, 'dealloc')`
    #print(f'\t\t\t- {NSStringFromClass(__class__)}: dealloc')
    pass

  @objc_method
  def initWithTitle_cellID_configHandlerName_(
    self,
    title,
    cellID,
    configHandlerName,
  ) -> ObjCInstance:
    self = ObjCInstance(send_super(
      __class__,
      self,
      'init',
      restype=objc_id,
    ))

    #print(f'\t{NSStringFromClass(__class__)}: initWithTitle_cellID_configHandlerName_')
    if self is None:
      return

    self.title = title
    self.cellID = cellID
    self.configHandlerName = configHandlerName

    return self

  @objc_method
  def targetView_(self, cell) -> ObjCInstance:
    return cell.contentView.subviews()[0] if cell is not None else None

