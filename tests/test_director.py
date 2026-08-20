from services.news_service import NewsService
from services.news_ranker import NewsRanker
from agents.script_director import ScriptDirector


def main():

    news_service = NewsService()
    ranker = NewsRanker()
    director = ScriptDirector()


    news = news_service.get_news(limit_per_source=2)

    news = ranker.remove_duplicates(news)


    episode = director.create_episode(news[:2])


    print("=" * 60)
    print("PODCAST IA - EPISODIO")
    print("=" * 60)


    for scene in episode:

        print(f"Personaje : {scene.character.name}")
        print(f"Voz       : {scene.character.voice}")
        print(f"Avatar    : {scene.character.avatar}")
        print(f"Fondo     : {scene.background}")
        print(f"Animación : {scene.animation}")
        print()
        print(scene.text)
        print("-" * 60)



if __name__ == "__main__":
    main()