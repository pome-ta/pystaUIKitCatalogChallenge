from functools import partial
from collections.abc import Callable  # use in Annotations
from typing import TypedDict, TypeVar  # use in Annotations

from .storyboard_prototype import PrototypeTableViewCell

__all__: list[str] = [
  'CellPrototype',
  'create_prototype_decorator',
]

T = TypeVar('T', bound=PrototypeTableViewCell)


class CellPrototype(TypedDict):
  cellClass: type[PrototypeTableViewCell]
  identifier: str


def _add_prototype(
  identifier: str,
  prototypes: list[CellPrototype],
) -> Callable[[type[T]], type[T]]:

  def _create_reuse_dict(cellClass: type[T]) -> type[T]:
    prototypes.append({
      'cellClass': cellClass,
      'identifier': identifier,
    })
    return cellClass

  return _create_reuse_dict


def create_prototype_decorator(
  prototypes: list[CellPrototype]
) -> Callable[[str], Callable[[type[T]], type[T]]]:
  return partial(_add_prototype, prototypes=prototypes)

