from pathlib import Path
import subprocess


class AudioService:

    def __init__(self):
        self.audio_dir = Path("audio/dialogue")
        self.output_dir = Path("audio/episodes")

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def create_episode(
        self,
        episode_number: int = 1,
        pause_ms: int = 700
    ):

        files = sorted(
            self.audio_dir.glob("*.mp3"),
            key=lambda file: int(file.stem.split("_")[0])
        )

        if not files:
            raise FileNotFoundError(
                "No hay archivos MP3 en audio/dialogue/"
            )

        output = (
            self.output_dir
            / f"episodio_{episode_number:02d}.mp3"
        )

        # Generamos un archivo de silencio de 0,7 segundos
        silence_file = self.output_dir / "silence.mp3"

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "lavfi",
                "-i",
                "anullsrc=r=24000:cl=mono",
                "-t",
                str(pause_ms / 1000),
                "-q:a",
                "9",
                str(silence_file)
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        # Creamos la lista para FFmpeg
        list_file = self.output_dir / "concat.txt"

        with open(list_file, "w", encoding="utf-8") as f:

            for index, audio_file in enumerate(files):

                f.write(
                    f"file '{audio_file.resolve()}'\n"
                )

                if index < len(files) - 1:

                    f.write(
                        f"file '{silence_file.resolve()}'\n"
                    )

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(list_file),
                "-c:a",
                "libmp3lame",
                "-b:a",
                "192k",
                str(output)
            ],
            check=True
        )

        print()
        print(f"Episodio generado: {output}")

        return output