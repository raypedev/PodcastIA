import asyncio

from services.tts_service import TTSService


async def main():

    tts = TTSService()

    audio = await tts.generate(
        text="Hola, este es nuestro primer episodio del podcast de inteligencia artificial.",
        voice="es-ES-AlvaroNeural",
        filename="test_edge.wav"
    )

    print(f"Audio generado: {audio}")


asyncio.run(main())