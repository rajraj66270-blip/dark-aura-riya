from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.utils import platform
from kivy.clock import Clock

class RiyaAuraApp(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=25, spacing=18, **kwargs)
        self.tts = None
        self.flash_state = False

        self.title_lbl = Label(
            text='DARK AURA RIYA',
            font_size='28sp',
            bold=True,
            color=(0.2, 0.9, 0.8, 1),
            size_hint=(1, 0.18)
        )
        self.add_widget(self.title_lbl)

        self.status_lbl = Label(
            text='जी बॉस! मैं रिया तैयार हूँ। हुक्म दीजिए बॉस!',
            font_size='18sp',
            halign='center',
            size_hint=(1, 0.28)
        )
        self.add_widget(self.status_lbl)

        self.cmd_input = TextInput(
            hint_text='बॉस, यहाँ लिखो या नीचे से बोलो...',
            multiline=False,
            font_size='18sp',
            size_hint=(1, 0.14)
        )
        self.add_widget(self.cmd_input)

        self.speak_btn = Button(
            text='बोलकर हुक्म दें (Mic)',
            font_size='20sp',
            background_color=(0.8, 0.2, 0.5, 1),
            size_hint=(1, 0.15)
        )
        self.speak_btn.bind(on_press=self.start_listening)
        self.add_widget(self.speak_btn)

        self.run_btn = Button(
            text='कमांड चलाएं',
            font_size='20sp',
            background_color=(0.1, 0.6, 0.9, 1),
            size_hint=(1, 0.13)
        )
        self.run_btn.bind(on_press=self.run_text_command)
        self.add_widget(self.run_btn)

        self.flash_btn = Button(
            text='टॉर्च ऑन / ऑफ',
            font_size='20sp',
            background_color=(0.2, 0.75, 0.4, 1),
            size_hint=(1, 0.13)
        )
        self.flash_btn.bind(on_press=self.toggle_torch)
        self.add_widget(self.flash_btn)

        if platform == 'android':
            Clock.schedule_once(self.init_android_features, 1)

    def init_android_features(self, dt):
        try:
            from android.permissions import request_permissions, Permission
            request_permissions([Permission.RECORD_AUDIO, Permission.CAMERA])
            from jnius import autoclass
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            TextToSpeech = autoclass('android.speech.tts.TextToSpeech')
            Locale = autoclass('java.util.Locale')
            self.tts = TextToSpeech(PythonActivity.mActivity, None)
            self.tts.setLanguage(Locale("hi", "IN"))
            Clock.schedule_once(lambda d: self.speak("जी बॉस! डार्क औरा रिया हाज़िर है।"), 1.5)
        except Exception as e:
            self.status_lbl.text = f'बॉस, सिस्टम तैयार हो रहा है: {e}'

    def speak(self, text):
        self.status_lbl.text = text
        if platform == 'android' and self.tts:
            try:
                from jnius import autoclass
                TextToSpeech = autoclass('android.speech.tts.TextToSpeech')
                self.tts.speak(text, TextToSpeech.QUEUE_FLUSH, None, None)
            except Exception:
                pass

    def start_listening(self, instance):
        if platform == 'android':
            try:
                from jnius import autoclass
                from android import activity
                PythonActivity = autoclass('org.kivy.android.PythonActivity')
                Intent = autoclass('android.content.Intent')
                RecognizerIntent = autoclass('android.speech.RecognizerIntent')

                intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
                intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE, "hi-IN")
                intent.putExtra(RecognizerIntent.EXTRA_PROMPT, "बोलिए बॉस, क्या हुक्म है?")

                activity.unbind(on_activity_result=self.on_speech_result)
                activity.bind(on_activity_result=self.on_speech_result)
                PythonActivity.mActivity.startActivityForResult(intent, 1001)
            except Exception as e:
                self.speak(f"माफ़ करना बॉस, माइक नहीं खुल पाया: {e}")
        else:
            self.speak("ओके बॉस! माइक मोड तैयार है।")

    def on_speech_result(self, request_code, result_code, intent):
        if request_code == 1001 and intent is not None:
            try:
                from jnius import autoclass
                RecognizerIntent = autoclass('android.speech.RecognizerIntent')
                results = intent.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)
                if results and results.size() > 0:
                    spoken_text = results.get(0)
                    self.cmd_input.text = spoken_text
                    Clock.schedule_once(lambda dt: self.process_command(spoken_text), 0.1)
            except Exception:
                pass

    def toggle_torch(self, instance):
        self.flash_state = not self.flash_state
        self.set_torch(self.flash_state)

    def set_torch(self, turn_on):
        if platform == 'android':
            try:
                from jnius import autoclass
                PythonActivity = autoclass('org.kivy.android.PythonActivity')
                Context = autoclass('android.content.Context')
                activity = PythonActivity.mActivity
                camera_manager = activity.getSystemService(Context.CAMERA_SERVICE)
                camera_id = camera_manager.getCameraIdList()[0]
                camera_manager.setTorchMode(camera_id, turn_on)
                if turn_on:
                    self.speak("ओके बॉस, लाइट चालू कर दी है।")
                else:
                    self.speak("ओके बॉस, लाइट बंद कर दी है।")
            except Exception as e:
                self.speak(f"माफ़ करना बॉस, टॉर्च में दिक्कत आ रही है: {e}")
        else:
            self.speak("ओके बॉस, टॉर्च " + ("ऑन" if turn_on else "ऑफ") + " कर दी है।")

    def run_text_command(self, instance):
        self.process_command(self.cmd_input.text)

    def process_command(self, raw_text):
        text = raw_text.strip().lower()
        if not text:
            self.speak("जी बॉस, हुक्म दीजिए! मैं सुन रही हूँ।")
            return

        if any(w in text for w in ['टॉर्च', 'torch', 'light', 'लाइट', 'फ्लैश']):
            if any(w in text for w in ['बंद', 'off', 'बुझा']):
                self.flash_state = False
                self.set_torch(False)
            else:
                self.flash_state = True
                self.set_torch(True)
        elif any(w in text for w in ['कौन हो', 'नाम', 'रिया', 'औरा', 'aura']):
            self.speak("जी बॉस! मैं आपकी अपनी डार्क औरा रिया हूँ, हमेशा आपकी सेवा में हाज़िर।")
        elif any(w in text for w in ['कैसे हो', 'कैसी हो', 'हाल']):
            self.speak("बिल्कुल बढ़िया बॉस! आप बताइए, आज क्या करना है बॉस?")
        else:
            self.speak(f"ओके बॉस! {raw_text} — आपका हुक्म सिर आँखों पर बॉस!")

class DarkAuraRiyaApp(App):
    def build(self):
        return RiyaAuraApp()

if __name__ == '__main__':
    DarkAuraRiyaApp().run()
              
