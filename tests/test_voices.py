from pathlib import Path

import soundfile as sf
from kokoro import KPipeline


pipeline = KPipeline(lang_code="e")

voices = [
    "af_heart",
    "af_bella",
    "af_nicole",
    "am_adam",
    "am_michael",
]

text = "Hola. Esta es una prueba de voz para nuestro podcast."

Path("audio").mkdir(exist_ok=True)

for voice in voices:

    print(f"Generando: {voice}")

    generator = pipeline(
        text,
        voice=voice
    )

    for _, _, audio in generator:

        output = f"audio/{voice}.wav"

        sf.write(
            output,
            audio,
            24000
        )

        print(f"OK: {output}")
        break