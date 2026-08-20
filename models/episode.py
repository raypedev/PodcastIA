from dataclasses import dataclass

from models.scene import Scene


@dataclass
class Episode:

    title: str
    scenes: list[Scene]