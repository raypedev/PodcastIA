from pathlib import Path

import edge_tts


class TTSService:

    def __init__(self):
        self.audio_dir = Path("audio")
        self.audio_dir.mkdir(exist_ok=True)

    async def generate(
        self,
        text: str,
        voice: str,
        filename: str
    ):

        output_path = self.audio_dir / filename

        communicate = edge_tts.Communicate(
            text,
            voice
        )

        await communicate.save(str(output_path))

        return output_path