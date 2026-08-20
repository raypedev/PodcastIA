import asyncio
import re
from pathlib import Path

from agents.orchestrator_agent import OrchestratorAgent
from services.tts_service import TTSService
from services.audio_service import AudioService


# Voces españolas de los personajes
VOICES = {
    "Host": "es-ES-AlvaroNeural",
    "Expert": "es-ES-ElviraNeural",
    "Humor": "es-ES-ManuelEsCUNeural",
    "Skeptic": "es-ES-XimenaNeural",
}


def get_next_episode_number():
    """Busca automáticamente el siguiente número de episodio."""

    episodes_dir = Path("audio/episodes")
    episodes_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    numbers = []

    for file in episodes_dir.glob("episodio_*.mp3"):

        match = re.search(
            r"episodio_(\d+)\.mp3",
            file.name
        )

        if match:
            numbers.append(
                int(match.group(1))
            )

    if not numbers:
        return 1

    return max(numbers) + 1


def parse_dialogue(script):
    """
    Convierte el guion en una lista de intervenciones.

    Acepta estos formatos:

    Host: Hola a todos...

    Host:
    Hola a todos...

    También permite textos de varias líneas.
    """

    dialogue = []
    current_speaker = None
    current_text = []

    speakers = {
        "Host",
        "Expert",
        "Humor",
        "Skeptic"
    }

    for raw_line in script.splitlines():

        line = raw_line.strip()

        # --------------------------------------------------
        # Línea vacía
        # --------------------------------------------------

        if not line:
            continue

        # --------------------------------------------------
        # Comprobar si empieza una nueva intervención
        # --------------------------------------------------

        match = re.match(
            r"^(Host|Expert|Humor|Skeptic):\s*(.*)$",
            line
        )

        if match:

            # Guardar la intervención anterior
            if current_speaker and current_text:

                text = " ".join(current_text).strip()

                if text:
                    dialogue.append(
                        {
                            "speaker": current_speaker,
                            "text": text
                        }
                    )

            # Nueva intervención
            current_speaker = match.group(1)

            text = match.group(2).strip()

            current_text = []

            if text:
                current_text.append(text)

        else:

            # --------------------------------------------------
            # Continuación de la intervención actual
            # --------------------------------------------------

            if current_speaker:
                current_text.append(line)

    # --------------------------------------------------
    # Guardar la última intervención
    # --------------------------------------------------

    if current_speaker and current_text:

        text = " ".join(current_text).strip()

        if text:
            dialogue.append(
                {
                    "speaker": current_speaker,
                    "text": text
                }
            )

    return dialogue


def clean_dialogue_folder():
    """Elimina los audios temporales del diálogo anterior."""

    dialogue_dir = Path("audio/dialogue")

    dialogue_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    for file in dialogue_dir.glob("*.mp3"):
        file.unlink()


async def generate_voices(dialogue):

    tts = TTSService()

    print()
    print("=" * 60)
    print("🎙️ GENERANDO VOCES")
    print("=" * 60)

    for index, line in enumerate(
        dialogue,
        start=1
    ):

        speaker = line["speaker"]
        text = line["text"]

        voice = VOICES[speaker]

        filename = (
            f"dialogue/"
            f"{index:03d}_{speaker.lower()}.mp3"
        )

        output = await tts.generate(
            text=text,
            voice=voice,
            filename=filename
        )

        print(
            f"[OK] {speaker}: {output}"
        )


def main():

    print("=" * 60)
    print("🎙️ PODCAST IA")
    print("=" * 60)

    # --------------------------------------------------
    # 1. Obtener número del próximo episodio
    # --------------------------------------------------

    episode_number = get_next_episode_number()

    print()
    print(
        f"🎬 Preparando episodio "
        f"{episode_number:02d}"
    )

    # --------------------------------------------------
    # 2. Generar guion
    # --------------------------------------------------

    orchestrator = OrchestratorAgent()

    print()
    print("=" * 60)
    print("✍️ GENERANDO GUION")
    print("=" * 60)

    script = orchestrator.generate_podcast()

    if not script:
        raise RuntimeError(
            "El generador no devolvió ningún guion."
        )

    # --------------------------------------------------
    # 3. Guardar guion
    # --------------------------------------------------

    episodes_dir = Path("audio/episodes")

    episodes_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    script_file = (
        episodes_dir
        / f"episodio_{episode_number:02d}.txt"
    )

    script_file.write_text(
        script,
        encoding="utf-8"
    )

    print()
    print(
        f"📝 Guion guardado: "
        f"{script_file}"
    )

    # --------------------------------------------------
    # 4. Analizar diálogo
    # --------------------------------------------------

    dialogue = parse_dialogue(script)

    if not dialogue:
        raise RuntimeError(
            "No se encontraron intervenciones "
            "de Host, Expert, Humor o Skeptic."
        )

    print()
    print(
        f"📝 Intervenciones encontradas: "
        f"{len(dialogue)}"
    )

    # --------------------------------------------------
    # 5. Limpiar audios anteriores
    # --------------------------------------------------

    print()
    print("🧹 Limpiando audios temporales...")

    clean_dialogue_folder()

    # --------------------------------------------------
    # 6. Generar voces
    # --------------------------------------------------

    asyncio.run(
        generate_voices(dialogue)
    )

    # --------------------------------------------------
    # 7. Unir todos los audios
    # --------------------------------------------------

    print()
    print("=" * 60)
    print("🎧 UNIENDO AUDIO")
    print("=" * 60)

    audio_service = AudioService()

    output = audio_service.create_episode(
        episode_number=episode_number,
        pause_ms=700
    )

    # --------------------------------------------------
    # 8. Final
    # --------------------------------------------------

    print()
    print("=" * 60)
    print("✅ PODCAST TERMINADO")
    print("=" * 60)

    print()
    print(
        f"📝 Guion:    {script_file}"
    )

    print(
        f"🎧 Episodio: {output}"
    )

    print()


if __name__ == "__main__":
    main()