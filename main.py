from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.09, 0.12, 1)


class SIMTesterApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        title = Label(
            text="SIM Number Tester",
            font_size=26,
            bold=True
        )

        self.sim1 = Label(
            text="SIM 1: Number Not Available",
            font_size=18
        )

        self.sim2 = Label(
            text="SIM 2: Number Not Available",
            font_size=18
        )

        test_button = Button(
            text="TEST SIM NUMBERS",
            font_size=20,
            size_hint=(1, 0.3)
        )

        test_button.bind(on_press=self.test_sim)

        layout.add_widget(title)
        layout.add_widget(self.sim1)
        layout.add_widget(self.sim2)
        layout.add_widget(test_button)

        return layout

    def test_sim(self, instance):
        self.sim1.text = "SIM 1: Number Not Available"
        self.sim2.text = "SIM 2: Number Not Available"


if __name__ == "__main__":
    SIMTesterApp().run()
