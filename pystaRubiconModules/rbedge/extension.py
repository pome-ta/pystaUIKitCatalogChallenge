from collections.abc import Callable  # use in Annotations
from typing import TypeVar  # use in Annotations

from pyrubicon.objc import ObjCClass, ObjCProtocol  # api
from pyrubicon.objc.runtime import libobjc

__all__: list[str] = [
  'add_extension',
  'extension_of',
]

T = TypeVar('T', bound=ObjCClass)
E = TypeVar('E', bound=type)


def register_methods(extension_class: type, objc_class: ObjCClass) -> None:
  for attr_name, obj in vars(extension_class).items():
    if hasattr(obj, 'class_register'):
      obj.class_register(objc_class, attr_name)


def add_extension(extension_class: type) -> Callable[[T], T]:
  """本体クラスに、定義済みの拡張クラスのメソッドを登録する。"""

  def decorator(objc_class: T) -> T:
    register_methods(extension_class, objc_class)
    return objc_class

  return decorator


def extension_of(
    objc_class: ObjCClass,
    *,
    protocols: tuple[ObjCProtocol, ...] = (),
) -> Callable[[E], E]:
  """拡張クラスのメソッドと、指定した protocol を本体クラスに登録する。"""

  def decorator(extension_class: E) -> E:
    register_methods(extension_class, objc_class)

    for protocol in protocols:
      if objc_class.conformsToProtocol_(protocol):
        continue

      if not libobjc.class_addProtocol(objc_class, protocol):
        raise RuntimeError(f'Failed to adopt protocol {protocol.name}')

    return extension_class

  return decorator

