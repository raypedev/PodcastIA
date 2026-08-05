import feedparser

from tools.base_tool import BaseTool


class RssTool(BaseTool):

    def run(self, url: str, limit: int = 5):

        feed = feedparser.parse(url)

        news = []

        for entry in feed.entries[:limit]:

            news.append({
                "title": getattr(entry, "title", ""),
                "link": getattr(entry, "link", ""),
                "published": getattr(entry, "published", ""),
                "summary": getattr(entry, "summary", "")
            })

        return news

    def openai(self):

        return self.run(
            "https://openai.com/news/rss.xml"
        )