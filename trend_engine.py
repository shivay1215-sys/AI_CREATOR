import feedparser
from datetime import datetime
from pathlib import Path

FEEDS = {
    "Bihar": "https://news.google.com/rss/search?q=Bihar&hl=hi&gl=IN&ceid=IN:hi",
    "India": "https://news.google.com/rss/search?q=India&hl=hi&gl=IN&ceid=IN:hi",
    "Technology": "https://news.google.com/rss/search?q=Technology+AI&hl=en-IN&gl=IN&ceid=IN:en",
    "Education": "https://news.google.com/rss/search?q=Education+India&hl=en-IN&gl=IN&ceid=IN:en",
}

def fetch_trends():
    results = []

    print("\n🔎 AI_CREATOR TREND RESEARCH")
    print("=" * 45)

    for category, url in FEEDS.items():
        print(f"\n📂 {category}")
        feed = feedparser.parse(url)

        if not feed.entries:
            print("अभी कोई जानकारी नहीं मिली।")
            continue

        for entry in feed.entries[:5]:
            title = entry.get("title", "शीर्षक उपलब्ध नहीं")
            link = entry.get("link", "")
            published = entry.get("published", "तिथि उपलब्ध नहीं")

            item = {
                "category": category,
                "title": title,
                "link": link,
                "published": published
            }
            results.append(item)

            print(f"\n• {title}")
            print(f"  📅 {published}")
            print(f"  🔗 {link}")

    # रिसर्च सेव करना
    folder = Path("research")
    folder.mkdir(exist_ok=True)

    filename = datetime.now().strftime("trends_%Y%m%d_%H%M%S.txt")
    filepath = folder / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("AI_CREATOR TREND RESEARCH\n")
        f.write(f"Date: {datetime.now()}\n\n")

        for item in results:
            f.write(f"Category: {item['category']}\n")
            f.write(f"Title: {item['title']}\n")
            f.write(f"Published: {item['published']}\n")
            f.write(f"Link: {item['link']}\n\n")

    print("\n" + "=" * 45)
    print(f"✅ कुल विषय मिले: {len(results)}")
    print(f"💾 सेव किया गया: {filepath}")

if __name__ == "__main__":
    fetch_trends()
