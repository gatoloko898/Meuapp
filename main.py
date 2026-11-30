from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class MeuApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=24, spacing=16)
        self.label = Label(text="Meu App no Android", font_size="22sp")
        btn = Button(text="Clicar", size_hint_y=None, height=120)
        btn.bind(on_press=self.clicar)
        layout.add_widget(self.label)
        layout.add_widget(btn)
        return layout

    def clicar(self, instance):
        self.label.text = "Funcionou!"


if __name__ == "__main__":
    MeuApp().run()
