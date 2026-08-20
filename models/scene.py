from dataclasses import dataclass

from models.character import Character


@dataclass
class Scene:

    character: Character
    text: str
    background: str
    animation: str