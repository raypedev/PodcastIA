from config.rss_sources import RSS_SOURCES
from tools.rss_tool import RssTool
from models.news import News

class NewsService:

    def __init__(self):
        self.rss = RssTool()

    def get_news(self, limit_per_source: int = 5):

        all_news = []

        for source, url in RSS_SOURCES.items():

            try:

                news = self.rss.run(url, limit_per_source)

                if not news:
                    print(f"📡 {source:<25} ❌ Feed vacío")
                    continue

                print(f"📡 {source:<25} ✅ {len(news)} noticias")

                for item in news:

                    news_item = News(
                        title=item.get("title", ""),
                        source=source,
                        link=item.get("link", ""),
                        published=item.get("published", ""),
                        summary=item.get("summary", "")
                    )

                    all_news.append(news_item) 

            except Exception as e:

                print(f"📡 {source:<25} ❌ {e}")

        return all_news