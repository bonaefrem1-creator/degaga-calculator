
            
import ast
import operator as op

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window


class CalculatorApp(App):

    def build(self):
        self.title = "Degaga Calculator"

        Window.clearcolor = (0.06, 0.07, 0.10, 1)

        main = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )

        title = Label(
            text="DEGAGA CALCULATOR",
            font_size=25,
            bold=True,
            color=(0.35, 0.85, 0.45, 1),
            size_hint_y=0.13
        )

        main.add_widget(title)

        self.display = TextInput(
            text="0",
            font_size=38,
            halign="right",
            multiline=False,
            readonly=True,
            background_color=(0.12, 0.14, 0.18, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(0.3, 0.9, 0.4, 1),
            size_hint_y=0.22
        )

        main.add_widget(self.display)

        buttons = [
            "AC", "DEL", "(", ")",
            "7", "8", "9", "÷",
            "4", "5", "6", "×",
            "1", "2", "3", "-",
            "0", ".", "%", "+"
        ]

        grid = GridLayout(
            cols=4,
            spacing=8,
            size_hint_y=0.55
        )

        for value in buttons:

            btn = Button(
                text=value,
                font_size=24,
                bold=True,
                background_normal="",
                background_color=self.button_color(value),
                color=(1, 1, 1, 1)
            )

            btn.bind(
                on_press=lambda instance:
                self.press(instance.text)
            )

            grid.add_widget(btn)

        main.add_widget(grid)

        equal = Button(
            text="=",
            font_size=30,
            bold=True,
            size_hint_y=0.12,
            background_normal="",
            background_color=(0.15, 0.65, 0.30, 1),
            color=(1, 1, 1, 1)
        )

        equal.bind(on_press=lambda x: self.calculate())

        main.add_widget(equal)

        return main

    def button_color(self, value):

        if value == "AC":
            return (0.85, 0.20, 0.20, 1)

        if value == "DEL":
            return (0.75, 0.40, 0.15, 1)

        if value in ["+", "-", "×", "÷", "%"]:
            return (0.15, 0.35, 0.65, 1)

        if value in ["(", ")"]:
            return (0.25, 0.30, 0.40, 1)

        return (0.18, 0.20, 0.25, 1)

    def press(self, value):

        current = self.display.text

        if value == "AC":
            self.display.text = "0"

        elif value == "DEL":
            self.display.text = current[:-1] or "0"

        else:
            if current == "0":
                self.display.text = value
            else:
                self.display.text += value

    def safe_math(self, node):

        operators = {
            ast.Add: op.add,
            ast.Sub: op.sub,
            ast.Mult: op.mul,
            ast.Div: op.truediv,
            ast.Mod: op.mod
        }

        if isinstance(node, ast.Expression):
            return self.safe_math(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Invalid number")

        if isinstance(node, ast.BinOp):
            operator = operators.get(type(node.op))

            if operator is None:
                raise ValueError("Invalid operation")

            left = self.safe_math(node.left)
            right = self.safe_math(node.right)

            if isinstance(node.op, ast.Div) and right == 0:
                raise ZeroDivisionError

            return operator(left, right)

        if isinstance(node, ast.UnaryOp):
            number = self.safe_math(node.operand)

            if isinstance(node.op, ast.USub):
                return -number

            if isinstance(node.op, ast.UAdd):
                return number

        raise ValueError("Invalid expression")

    def calculate(self):

        try:
            expression = self.display.text

            expression = expression.replace("×", "*")
            expression = expression.replace("÷", "/")

            result = self.safe_math(
                ast.parse(expression, mode="eval")
            )

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.display.text = str(result)

        except ZeroDivisionError:
            self.display.text = "Cannot divide by zero"

        except Exception:
            self.display.text = "Error"

if __name__ == "__main__":
    CalculatorApp().run()
    
