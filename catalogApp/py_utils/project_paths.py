from pathlib import Path
from os import PathLike  # use in Annotations

__all__: list[str] = [
  'upstream_resources_path',
  'project_root_path',
  'modules_root_path',
]

_CURRENT_DIR = Path(__file__).resolve().parent
_TARGET_DIR_NAME = 'UIKitCatalogCreatingAndCustomizingViewsAndControls'
_MODULES_DIR_NAME = 'pystaRubiconModules'

_target_path = next(
  (parent / _TARGET_DIR_NAME
   for parent in _CURRENT_DIR.parents if (parent / _TARGET_DIR_NAME).is_dir()),
  None,
)


# xxx: `resource` か？しかし、呼び先でも`UIKitCatalogCreatingAndCustomizingViewsAndControls` は指定して欲しいので、一旦`resources`
def upstream_resources_path(*args: str | PathLike[str]) -> Path:
  return Path(_target_path.parent, *args)


def project_root_path(*args: str | PathLike[str]) -> Path:
  return Path(_target_path.parent, *args)


def modules_root_path(*args: str | PathLike[str]) -> Path:
  return Path(_target_path, _MODULES_DIR_NAME, *args)

