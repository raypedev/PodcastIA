import re
from pathlib import Path

from services.tts_service import TTSService


class DialogueService:

    VOICES = {
        "Host": "es-ES-AlvaroNeural",
        "Expert": "es-ES-ElviraNeural",
        "Humor": "es-ES-ManuelEsCUNeural",
        "Skeptic": "es-ES-XimenaNeural",
    }

    def __init__(self):
        self.tts = TTSService()
        self.audio_dir = Path("audio/dialogue")
        self.audio_dir.mkdir(parents=True, exist_ok=True)

    def parse_dialogue(self, text: str):

        lines = []

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            match = re.match(
                r"^(Host|Expert|Humor|Skeptic)\s*:\s*(.+)$",
                line,
                re.IGNORECASE
            )

            if match:

                speaker = match.group(1).capitalize()
                dialogue = match.group(2).strip()

                lines.append({
                    "speaker": speaker,
                    "text": dialogue
                })

        return lines

    async def generate(self, text: str):

        dialogue = self.parse_dialogue(text)

        if not dialogue:
            raise ValueError(
                "No se encontraron líneas de diálogo válidas."
            )

        generated_files = []

        for number, line in enumerate(dialogue, start=1):

            speaker = line["speaker"]
            dialogue_text = line["text"]

            voice = self.VOICES[speaker]

            filename = (
                f"{number:03d}_{speaker.lower()}.mp3"
            )

            audio = await self.tts.generate(
                text=dialogue_text,
                voice=voice,
                filename=f"dialogue/{filename}"
            )

            generated_files.append(audio)

            print(
                f"[OK] {speaker}: {audio}"
            )

        return generated_files