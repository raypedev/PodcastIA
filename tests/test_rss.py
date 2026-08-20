from tools.rss_tool import RssTool

rss = RssTool()

news = rss.openai()

print("=" * 60)
print("ÚLTIMAS NOTICIAS DE OPENAI")
print("=" * 60)

for i, item in enumerate(news, start=1):

    print(f"\n{i}. {item['title']}")
    print(item["published"])