from models.news import News


class NewsRanker:

    def remove_duplicates(self, news_list: list[News]) -> list[News]:

        unique_news = []

        titles = set()

        for news in news_list:

            title = news.title.strip().lower()

            if title in titles:
                continue

            titles.add(title)

            unique_news.append(news)

        return unique_news