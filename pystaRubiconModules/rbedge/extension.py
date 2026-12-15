from collections.abc import Callable  # use in Annotations
from typing import TypeVar  # use in Annotations

from pyrubicon.objc import ObjCClass, ObjCProtocol  # api
from pyrubicon.objc.runtime import libobjc

__all__: list[str] = [
  'add_extension',
  'extension_of',
  'register_methods',
]

T = TypeVar('T', bound=ObjCClass)
E = TypeVar('E', bound=type)


def register_methods(extension_class: type, objc_class: ObjCClass) -> None:
  """拡張クラスで定義したメソッドを、対象の Objective-C クラスに登録"""
  for attr_name, obj in vars(extension_class).items():
    if hasattr(obj, 'class_register'):
      obj.class_register(objc_class, attr_name)


def _register_extension(
  extension_class: type,
  objc_class: ObjCClass,
  protocols: tuple[ObjCProtocol, ...],
) -> None:
  register_methods(extension_class, objc_class)

  for protocol in protocols:
    if objc_class.conformsToProtocol_(protocol):
      continue

    if not libobjc.class_addProtocol(objc_class, protocol):
      raise RuntimeError(
        f'Failed to adopt protocol {protocol.name} on {objc_class.name}')


def add_extension(
    extension_class: type,
    *,
    protocols: tuple[ObjCProtocol, ...] = (),
) -> Callable[[T], T]:
  """本体クラスに付けて、先に定義した拡張を登録"""

  def decorator(objc_class: T) -> T:
    _register_extension(extension_class, objc_class, protocols)
    return objc_class

  return decorator


def extension_of(
    objc_class: ObjCClass,
    *,
    protocols: tuple[ObjCProtocol, ...] = (),
) -> Callable[[E], E]:
  """拡張クラスに付けて、先に定義した本体クラスへ登録"""

  def decorator(extension_class: E) -> E:
    _register_extension(extension_class, objc_class, protocols)
    return extension_class

  return decorator

