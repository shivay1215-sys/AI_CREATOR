from datetime import datetime
from pathlib import Path

def create_script(topic):
    print("\n" + "=" * 40)
    print("       AI_CREATOR CONTENT ENGINE")
    print("=" * 40)

    print(f"\nविषय: {topic}")

    print("\n🎯 HOOK (शुरुआत)")
    print(f"क्या आप जानते हैं {topic} के बारे में एक रोचक बात? आज जानिए!")

    print("\n📝 मुख्य कंटेंट")
    print(f"आज हम बात करेंगे {topic} के बारे में।")
    print("इस विषय को आसान भाषा में समझते हैं।")
    print("यह जानकारी आपके लिए उपयोगी हो सकती है।")
    print("वीडियो बनाने से पहले तथ्यों की जाँच ज़रूर करें।")

    print("\n🎬 ENDING")
    print("अगर वीडियो उपयोगी लगा तो इसे शेयर करें और ऐसे वीडियो के लिए जुड़े रहें।")

    print("\n📌 TITLE")
    print(f"{topic} | आसान भाषा में जानिए")

    print("\n#️⃣ HASHTAGS")
    print("#Hindi #Knowledge #Shorts #AI_CREATOR")

    # Draft को फाइल में सुरक्षित करना
    folder = Path("scripts/drafts")
    folder.mkdir(parents=True, exist_ok=True)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".txt"
    filepath = folder / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"Topic: {topic}\n")
        f.write(f"Created: {datetime.now()}\n\n")
        f.write("Hook:\n")
        f.write(f"क्या आप जानते हैं {topic} के बारे में एक रोचक बात?\n\n")
        f.write("Main Content:\n")
        f.write(f"आज हम बात करेंगे {topic} के बारे में।\n")
        f.write("इस विषय को आसान भाषा में समझते हैं।\n")
        f.write("यह जानकारी आपके लिए उपयोगी हो सकती है।\n")
        f.write("वीडियो बनाने से पहले तथ्यों की जाँच ज़रूर करें।\n\n")
        f.write("Ending:\n")
        f.write("अगर वीडियो उपयोगी लगा तो इसे शेयर करें और ऐसे वीडियो के लिए जुड़े रहें।\n\n")
        f.write(f"Title: {topic} | आसान भाषा में जानिए\n")
        f.write("\nHashtags: #Hindi #Knowledge #Shorts #AI_CREATOR\n")

    print(f"\n✅ Draft सेव हो गया: {filepath}")

def main():
    topic = input("\nवीडियो का विषय लिखो: ").strip()

    if not topic:
        print("विषय खाली नहीं हो सकता!")
        return

    create_script(topic)

if __name__ == "__main__":
    main()
