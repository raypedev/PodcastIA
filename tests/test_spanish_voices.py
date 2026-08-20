import asyncio
import edge_tts
from pathlib import Path


TEXT = (
    "Hola, bienvenidos al podcast. "
    "Hoy vamos a hablar de las noticias más importantes "
    "sobre inteligencia artificial."
)

VOICES = {
    "alvaro": "es-ES-AlvaroNeural",
    "elvira": "es-ES-ElviraNeural",
    "manuel": "es-ES-ManuelEsCUNeural",
    "ximena": "es-ES-XimenaNeural",
}


async def generate_voice(name, voice):

    output_dir = Path("audio")
    output_dir.mkdir(exist_ok=True)

    output = output_dir / f"test_{name}.mp3"

    communicate = edge_tts.Communicate(
        TEXT,
        voice
    )

    await communicate.save(str(output))

    print(f"OK: {output}")


async def main():

    for name, voice in VOICES.items():

        print(f"Generando {name}...")

        await generate_voice(name, voice)


asyncio.run(main())