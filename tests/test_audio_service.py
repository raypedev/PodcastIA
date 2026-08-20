from services.audio_service import AudioService


service = AudioService()

episode = service.create_episode(
    episode_number=1,
    pause_ms=700
)

print(f"\nListo: {episode}")