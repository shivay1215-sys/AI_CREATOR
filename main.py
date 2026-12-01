import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView


def safe_fetch_trends():
    try:
        from trend_engine import fetch_trends
        items = fetch_trends()
        if not items:
            return "कोई ट्रेंड नहीं मिला।"
        lines = []
        for item in items[:8]:
            cat = item.get("category", "General")
            title = item.get("title", "शीर्षक नहीं")
            lines.append(f"[{cat}] {title}")
        return "\n".join(lines)
    except Exception as exc:
        return f"Trend Engine त्रुटि: {exc}"


def safe_create_script(topic):
    clean_topic = (topic or "").strip()
    if not clean_topic:
        return "कृपया पहले कोई विषय (Topic) लिखें।"
    try:
        from content_engine import create_script
        create_script(clean_topic)
        return f"स्क्रिप्ट ड्राफ़्ट तैयार और scripts/drafts में सेव हो गया:\nविषय: {clean_topic}"
    except Exception as exc:
        return f"Content Engine त्रुटि: {exc}"


class HomeScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=16, spacing=12, **kwargs)

        self.header_label = Label(
            text="AI_CREATOR — Home Screen",
            size_hint_y=None,
            height=48,
            bold=True,
        )
        self.add_widget(self.header_label)

        self.status_label = Label(
            text="स्थिति: तैयार | मोड: Zero-Budget (RSS + Script + UI)",
            size_hint_y=None,
            height=36,
        )
        self.add_widget(self.status_label)

        self.topic_input = TextInput(
            hint_text="यहाँ विषय लिखें (उदाहरण: Bihar Education Update)",
            multiline=False,
            size_hint_y=None,
            height=48,
        )
        self.add_widget(self.topic_input)

        btn_row = BoxLayout(size_hint_y=None, height=48, spacing=10)
        self.trend_btn = Button(text="Trends देखें")
        self.trend_btn.bind(on_press=self.on_trends_click)
        self.script_btn = Button(text="Script बनाएँ")
        self.script_btn.bind(on_press=self.on_script_click)
        btn_row.add_widget(self.trend_btn)
        btn_row.add_widget(self.script_btn)
        self.add_widget(btn_row)

        scroll = ScrollView(size_hint=(1, 1))
        self.output_label = Label(
            text="यहाँ ट्रेंड्स या स्क्रिप्ट की जानकारी दिखेगी...",
            size_hint_y=None,
            text_size=(760, None),
            halign="left",
            valign="top",
        )
        self.output_label.bind(
            texture_size=lambda instance, value: setattr(instance, "height", value[1] + 20)
        )
        self.bind(
            width=lambda instance, value: setattr(
                self.output_label, "text_size", (max(200, value[0] - 32), None)
            )
        )
        scroll.add_widget(self.output_label)
        self.add_widget(scroll)

    def on_trends_click(self, _instance):
        self.status_label.text = "स्थिति: ट्रेंड्स लाए जा रहे हैं..."
        self.output_label.text = safe_fetch_trends()
        self.status_label.text = "स्थिति: ट्रेंड्स अपडेट हुए"

    def on_script_click(self, _instance):
        topic = self.topic_input.text
        self.status_label.text = "स्थिति: स्क्रिप्ट बनाई जा रही है..."
        self.output_label.text = safe_create_script(topic)
        self.status_label.text = "स्थिति: स्क्रिप्ट प्रक्रिया पूरी"


class AICreatorApp(App):
    title = "AI_CREATOR"

    def build(self):
        return HomeScreen()


if __name__ == "__main__":
    os.environ.setdefault("KIVY_NO_ARGS", "1")
    AICreatorApp().run()
