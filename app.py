import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW

class MyPyIApp(toga.App):
    def startup(self):
        self.main_window = toga.MainWindow(title=self.formal_name)

        self.label = toga.Label(
            "Hello from Python on iOS!",
            style=Pack(padding=(10, 10))
        )

        self.count = 0
        self.button = toga.Button(
            "Tap me",
            on_press=self.on_button_press,
            style=Pack(padding=10)
        )

        box = toga.Box(style=Pack(direction=COLUMN, padding=12))
        row = toga.Box(style=Pack(direction=ROW))
        row.add(self.button)
        row.add(self.label)
        box.add(row)

        self.main_window.content = box
        self.main_window.show()

    def on_button_press(self, widget):
        self.count += 1
        self.label.text = f"Tapped {self.count} time{'s' if self.count != 1 else ''}!"

def main():
    return MyPyIApp()
