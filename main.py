from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from jnius import autoclass

PythonActivity = autoclass('org.kivy.android.PythonActivity')
tts = autoclass('android.speech.tts.TextToSpeech')(PythonActivity.mActivity, None)

class PlaylistApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')
        self.label = Label(text="Λίστα τραγουδιών (Demo)")
        btn = Button(text="Ανακοίνωση")
        btn.bind(on_press=self.announce)
        layout.add_widget(self.label)
        layout.add_widget(btn)
        return layout

    def announce(self, instance):
        tts.speak("Επόμενο τραγούδι: Δοκιμή", 0, None, None)

PlaylistApp().run()
