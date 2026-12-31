
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class CalculatorApp(App):

    def build(self):
        self.title = "Degaga Calculator"

        layout = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=6
    self.display = TextInput(layout.add_widget(Label(
    text="DEGAGA CALCULATOR",
    font_size=25,
    color=(1, 0.8, 0.2, 1),
    size_hint=(1, 0.15)
))    )

        self.display = TextInput(
            text="0",
            readonly=True,
            font_size=35,
            size_hint=(1, 0.3),
            background_color=(0.92, 0.95, 1, 1),
            foreground_color=(0.05, 0.10, 0.20, 1)
        )

        layout.add_widget(self.display)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"]
        ]

        for row in buttons:
            line = BoxLayout(spacing=6)

            for item in row:
                btn = Button(
                    text=item,
                    font_size=25,
                    background_normal="",
                    background_color=(0.12, 0.35, 0.60, 1),
                    color=(1, 1, 1, 1)
                )

                if item == "=":
                    btn.background_color = (0.10, 0.55, 0.30, 1)
                elif item == "C":
                    btn.background_color = (0.75, 0.18, 0.18, 1)

                btn.bind(on_press=self.click)
                line.add_widget(btn)

            layout.add_widget(line)

        return layout

    def click(self, button):
        value = button.text

        if value == "C":
            self.display.text = "0"

        elif value == "=":
            try:
                self.display.text = str(
                    eval(self.display.text)
                )
            except:
                self.display.text = "Error"

        else:
            if self.display.text == "0":
                self.display.text = value
            else:
                self.display.text += value


CalculatorApp().run()
from kivy.uix.label import Label