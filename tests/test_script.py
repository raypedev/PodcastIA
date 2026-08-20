import asyncio

from agents.orchestrator_agent import OrchestratorAgent
from services.dialogue_service import DialogueService
from services.audio_service import AudioService


def main():

    print("=" * 60)
    print("PODCAST AI")
    print("=" * 60)

    # 1. Generar guion
    print("\n✍️ Creando guion...")

    orchestrator = OrchestratorAgent()

    script = orchestrator.generate_podcast()

    print("\n" + "=" * 60)
    print("GUION DEL PODCAST")
    print("=" * 60)

    print(script)

    # 2. Generar voces
    print("\n" + "=" * 60)
    print("🎙️ GENERANDO VOCES")
    print("=" * 60)

    async def generate_audio():

        dialogue_service = DialogueService()

        files = await dialogue_service.generate(script)

        return files

    files = asyncio.run(generate_audio())

    print("\n" + "=" * 60)
    print("🎧 UNIENDO AUDIO")
    print("=" * 60)

    # 3. Unir todos los MP3
    audio_service = AudioService()

    episode = audio_service.create_episode(
        episode_number=1,
        pause_ms=700
    )

    print("\n" + "=" * 60)
    print("✅ PODCAST TERMINADO")
    print("=" * 60)

    print(f"\n🎧 Episodio: {episode}")


if __name__ == "__main__":
    main()