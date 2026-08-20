from dataclasses import dataclass


@dataclass
class Character:

    name: str
    voice: str
    avatar: str
    default_emotion: str