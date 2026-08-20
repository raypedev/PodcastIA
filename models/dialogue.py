from dataclasses import dataclass


@dataclass
class DialogueLine:

    speaker: str
    emotion: str
    text: str