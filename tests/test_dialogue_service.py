import asyncio

from services.dialogue_service import DialogueService


TEXT = """
Host: Bienvenidos al podcast. Hoy vamos a hablar de las novedades más importantes de la inteligencia artificial.

Expert: Esta tecnología está avanzando muy rápido y cada semana aparecen nuevos modelos y herramientas.

Humor: Mientras tanto, yo sigo esperando una inteligencia artificial que me haga la cena y además friegue los platos.

Skeptic: Eso estaría muy bien, pero antes de emocionarnos deberíamos comprobar qué pueden hacer realmente estas herramientas.
"""


async def main():

    service = DialogueService()

    files = await service.generate(TEXT)

    print()
    print("EPISODIO GENERADO")
    print("=================")

    for file in files:
        print(file)


asyncio.run(main())