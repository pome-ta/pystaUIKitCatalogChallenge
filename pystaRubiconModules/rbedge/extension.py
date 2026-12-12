from collections.abc import Callable  # use in Annotations
from typing import TypeVar  # use in Annotations

from pyrubicon.objc import ObjCClass  # api

__all__: list[str] = [
  'add_extension',
  'register_methods',
]

T = TypeVar('T', bound=ObjCClass)


def register_methods(extension_class: type, objc_class: ObjCClass) -> None:
  for attr_name, obj in vars(extension_class).items():
    if hasattr(obj, 'class_register'):
      obj.class_register(objc_class, attr_name)


def add_extension(extension_class: type) -> Callable[[T], T]:

  def decorator(objc_class: T) -> T:
    register_methods(extension_class, objc_class)
    return objc_class

  return decorator

