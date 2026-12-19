from pyrubicon.objc import objc_const, ObjCInstance  # api
from pyrubicon.objc.runtime import load_library

__all__: list[str] = [
  'framework',
  '_get_const',
]

framework = load_library('CoreGraphics')


def _get_const(global_variable_name) -> ObjCInstance:
  return objc_const(framework, global_variable_name)
