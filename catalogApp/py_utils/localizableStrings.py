import re
from functools import cache
from pathlib import Path
from types import MappingProxyType

from .project_paths import upstream_resources_path

__all__ = [
  'localizedString',
]

_TARGET_URI = 'UIKitCatalogCreatingAndCustomizingViewsAndControls/UIKitCatalog/Base.lproj/Localizable.strings'

localizable_path = upstream_resources_path(_TARGET_URI)

_ENTRY_PATTERN = re.compile(
  r'"(?P<key>(?:\\.|[^"\\])*)"\s*=\s*"(?P<value>(?:\\.|[^"\\])*)"\s*;')


def _parse_strings(path: Path) -> dict[str, str]:
  """`.strings` ファイルを読み込み、コメントを除外してキーと値の辞書を返す"""
  raw_text = path.read_text(encoding='utf-8')
  no_block_comments = re.sub(
    r'/\*.*?\*/',
    '',
    raw_text,
    flags=re.DOTALL,
  )
  no_comments = re.sub(r'(?m)//.*$', '', no_block_comments)

  return {m['key']: m['value'] for m in _ENTRY_PATTERN.finditer(no_comments)}


@cache
def _load_table(path: Path = localizable_path) -> MappingProxyType[str, str]:
  """指定パスの翻訳テーブルを一度だけ読み込み、読み取り専用辞書として返す"""
  return MappingProxyType(_parse_strings(path))


def localizedString(key: str) -> str:
  """指定されたキーに対応するローカライズ文字列を返す。未定義時は `key` を返す"""
  return _load_table().get(key, key)

