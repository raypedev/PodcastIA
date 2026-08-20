import asyncio

from services.tts_service import TTSService


DIALOGUE = [
    (
        "Host",
        "es-ES-AlvaroNeural",
        "Bienvenidos al podcast. Hoy vamos a hablar de las novedades más importantes de la inteligencia artificial."
    ),
    (
        "Expert",
        "es-ES-ElviraNeural",
        "Exactamente. Esta tecnología está avanzando muy rápido y cada semana aparecen nuevas herramientas y modelos."
    ),
    (
        "Humor",
        "es-ES-ManuelEsCUNeural",
        "Mientras tanto, yo sigo esperando una inteligencia artificial que me haga la cena y además friegue los platos."
    ),
    (
        "Skeptic",
        "es-ES-XimenaNeural",
        "Eso estaría muy bien, pero antes de emocionarnos deberíamos comprobar qué pueden hacer realmente estas herramientas."
    ),
]


async def main():

    tts = TTSService()

    for number, (speaker, voice, text) in enumerate(DIALOGUE, start=1):

        filename = f"dialogue_{number:02d}_{speaker.lower()}.mp3"

        audio = await tts.generate(
            text=text,
            voice=voice,
            filename=filename
        )

        print(f"{speaker}: {audio}")


asyncio.run(main())