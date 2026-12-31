import random
import sys

class PornPoet:
    def __init__(self):
        # Standard English erotic verses
        self.english_lines = [
            "Your skin glows like neon under the city lights,",
            "I want to trace every curve with my fingertips.",
            "The air is thick with the scent of your desire,",
            "Whisper my name against your trembling lips.",
            "In the silence of the night, your breath is my only guide,",
            "A symphony of flesh where we both abide."
        ]
        
        # Argentine Spanish (Lunfardo) erotic verses
        self.argentine_lines = [
            "Che, boludo, tu piel brilla como el neón en la noche,",
            "Quiero recorrer cada curva con mis dedos de locos.",
            "El aire está cargado de ese olor que me vuelve loco,",
            "Susurrá mi nombre en tus labios temblorosos, che.",
            "En el silencio del asfalto, tu aliento es mi guía,",
            "Una sinfonía de carne donde nos desviamos."
        ]

    def generate(self, language='en'):
        if language == 'es':
            return random.choice(self.argentine_lines)
        return random.choice(self.english_lines)

if __name__ == "__main__":
    poet = PornPoet()
    print("🍑 SpyAdmin Porn Poet v1.0")
    lang = input("Choose language (1 for English, 2 for Argentine Spanish): ")
    
    if lang == '2':
        print(f"\n🇦🇷 {poet.generate('es')}")
    else:
        print(f"\n🇬🇧 {poet.generate('en')}")