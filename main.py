
import os
import json

import arabic_reshaper
from bidi.algorithm import get_display

from kivy.app import App
from kivy.metrics import dp
from kivy.core.text import LabelBase
from kivy.core.clipboard import Clipboard
from kivy.graphics import Color, Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.slider import Slider
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup


# إعداد الخط العربي
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(BASE_DIR, "arabic.ttf")

if not os.path.exists(FONT_PATH):
    raise FileNotFoundError("لم يتم العثور على arabic.ttf بجانب main.py")

LabelBase.register(
    name="Arabic",
    fn_regular=FONT_PATH
)


def ar(text):
    """تشكيل الحروف العربية وضبط اتجاه النص."""
    return get_display(
        arabic_reshaper.reshape(str(text))
    )


BG = (0.035, 0.055, 0.10, 1)
CARD = (0.08, 0.12, 0.20, 1)
BLUE = (0.10, 0.48, 0.95, 1)
GREEN = (0.05, 0.55, 0.35, 1)
WHITE = (1, 1, 1, 1)

GAMES = [
    "PUBG Mobile",
    "Free Fire",
    "Call of Duty Mobile",
    "Fortnite",
    "Blood Strike",
    "Apex Legends",
    "Standoff 2",
    "Critical Ops",
    "ألعاب أخرى"
]

DEVICES = [
    "هاتف ضعيف",
    "هاتف متوسط",
    "هاتف قوي",
    "هاتف ألعاب"
]

STYLES = [
    "سريع",
    "متوازن",
    "دقيق"
]

NAMES = [
    "الكاميرا",
    "النقطة الحمراء",
    "منظار 2X",
    "منظار 4X",
    "منظار القناصة",
    "النظرة الحرة"
]

PRESETS = {
    "سريع": [180, 170, 150, 130, 85, 160],
    "متوازن": [120, 110, 100, 90, 60, 100],
    "دقيق": [90, 85, 75, 65, 45, 80]
}


class SensiPro(App):

    def build(self):
        self.title = "SENSI PRO"

        self.values = dict(
            zip(NAMES, PRESETS["متوازن"])
        )

        self.game = GAMES[0]
        self.device = DEVICES[1]
        self.style = "متوازن"

        self.root_box = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(12)
        )

        with self.root_box.canvas.before:
            Color(*BG)
            self.bg_rect = Rectangle(
                pos=self.root_box.pos,
                size=self.root_box.size
            )

        self.root_box.bind(
            pos=self.update_bg,
            size=self.update_bg
        )

        self.home()
        return self.root_box

    def update_bg(self, obj, value):
        self.bg_rect.pos = obj.pos
        self.bg_rect.size = obj.size

    def label(self, text, size=17, color=WHITE):
        return Label(
            text=ar(text),
            font_name="Arabic",
            font_size=dp(size),
            color=color,
            size_hint_y=None,
            height=dp(48),
            halign="center",
            valign="middle"
        )

    def button(self, text, callback, color=BLUE):
        btn = Button(
            text=ar(text),
            font_name="Arabic",
            size_hint_y=None,
            height=dp(54),
            background_normal="",
            background_color=color,
            color=WHITE,
            font_size=dp(16)
        )
        btn.bind(on_release=callback)
        return btn

    def spinner(self, values, selected, callback):
        options = [ar(v) for v in values]

        widget = Spinner(
            text=ar(selected),
            values=options,
            font_name="Arabic",
            font_size=dp(15),
            size_hint_y=None,
            height=dp(50),
            background_normal="",
            background_color=CARD,
            color=WHITE
        )

        widget.bind(
            text=lambda obj, val:
            callback(obj, val)
        )

        return widget

    def home(self, *args):
        self.root_box.clear_widgets()

        self.root_box.add_widget(
            self.label("SENSI PRO", 32, BLUE)
        )

        self.root_box.add_widget(
            self.label(
                "إعدادات الحساسية لجميع الألعاب",
                18
            )
        )

        self.root_box.add_widget(
            self.label(
                "خصص إعداداتك حسب هاتفك وأسلوب لعبك"
            )
        )

        self.root_box.add_widget(
            self.button(
                "⚡ إنشاء الحساسية",
                self.settings
            )
        )

        self.root_box.add_widget(
            self.button(
                "💾 الإعدادات المحفوظة",
                self.saved,
                GREEN
            )
        )

        self.root_box.add_widget(
            self.button(
                "ℹ️ حول التطبيق",
                self.about,
                CARD
            )
        )

        self.root_box.add_widget(
            self.label("SENSI PRO  -  VERSION 1.0", 12)
        )

    def settings(self, *args):
        self.root_box.clear_widgets()

        scroll = ScrollView()

        content = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            padding=dp(8),
            size_hint_y=None
        )

        content.bind(
            minimum_height=content.setter("height")
        )

        content.add_widget(
            self.label("إنشاء الحساسية", 25, BLUE)
        )

        content.add_widget(
            self.label("اختر اللعبة")
        )

        content.add_widget(
            self.spinner(
                GAMES,
                self.game,
                self.change_game
            )
        )

        content.add_widget(
            self.label("اختر نوع الهاتف")
        )

        content.add_widget(
            self.spinner(
                DEVICES,
                self.device,
                self.change_device
            )
        )

        content.add_widget(
            self.label("أسلوب اللعب")
        )

        content.add_widget(
            self.spinner(
                STYLES,
                self.style,
                self.change_style
            )
        )

        content.add_widget(
            self.label("تعديل الحساسية يدوياً", 21, BLUE)
        )

        self.sliders = {}

        for name in NAMES:

            group = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(100),
                spacing=dp(3)
            )

            value_label = self.label(
                f"{name}: {self.values[name]}"
            )

            slider = Slider(
                min=0,
                max=200,
                value=self.values[name],
                cursor_size=(dp(20), dp(20))
            )

            slider.bind(
                value=lambda obj, val, n=name, l=value_label:
                self.change_value(n, val, l)
            )

            self.sliders[name] = slider

            group.add_widget(value_label)
            group.add_widget(slider)

            content.add_widget(group)

        content.add_widget(
            self.button(
                "إنشاء الإعدادات المقترحة",
                self.generate
            )
        )

        content.add_widget(
            self.button(
                "حفظ الإعدادات",
                self.save,
                GREEN
            )
        )

        content.add_widget(
            self.button(
                "نسخ الإعدادات",
                self.copy
            )
        )

        content.add_widget(
            self.button(
                "العودة للرئيسية",
                self.home,
                CARD
            )
        )

        scroll.add_widget(content)
        self.root_box.add_widget(scroll)

    def change_game(self, obj, value):
        self.game = self.from_display(value, GAMES)

    def change_device(self, obj, value):
        self.device = self.from_display(value, DEVICES)

    def change_style(self, obj, value):
        self.style = self.from_display(value, STYLES)

    def from_display(self, value, choices):
        for item in choices:
            if ar(item) == value:
                return item
        return value

    def change_value(self, name, value, label):
        self.values[name] = round(value)
        label.text = ar(
            f"{name}: {round(value)}"
        )

    def generate(self, *args):
        preset = PRESETS[self.style]

        for name, value in zip(NAMES, preset):
            self.values[name] = value
            self.sliders[name].value = value

        self.message("تم إنشاء الإعدادات المقترحة بنجاح")

    def save(self, *args):
        data = {
            "game": self.game,
            "device": self.device,
            "style": self.style,
            "values": self.values
        }

        path = os.path.join(
            self.user_data_dir,
            "settings.json"
        )

        with open(path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )

        self.message("تم حفظ الإعدادات بنجاح")

    def saved(self, *args):
        path = os.path.join(
            self.user_data_dir,
            "settings.json"
        )

        if not os.path.exists(path):
            self.message("لا توجد إعدادات محفوظة")
            return

        with open(path, encoding="utf-8") as file:
            data = json.load(file)

        message = (
            f"اللعبة: {data['game']}\n"
            f"الهاتف: {data['device']}\n"
            f"الأسلوب: {data['style']}\n"
        )

        self.message(message)

    def copy(self, *args):
        result = [
            "SENSI PRO",
            f"Game: {self.game}",
            f"Device: {self.device}",
            f"Style: {self.style}"
        ]

        for name, value in self.values.items():
            result.append(f"{name}: {value}")

        Clipboard.copy("\n".join(result))

        self.message("تم نسخ الإعدادات")

    def message(self, text):
        popup = Popup(
            title="SENSI PRO",
            title_font="Arabic",
            content=Label(
                text=ar(text),
                font_name="Arabic",
                halign="center",
                valign="middle"
            ),
            size_hint=(0.88, 0.4)
        )

        popup.open()

    def about(self, *args):
        self.message(
            "SENSI PRO\n"
            "تطبيق لإنشاء وحفظ إعدادات الحساسية.\n"
            "القيم المقترحة قابلة للتعديل."
        )


if __name__ == "__main__":
    SensiPro().run()
