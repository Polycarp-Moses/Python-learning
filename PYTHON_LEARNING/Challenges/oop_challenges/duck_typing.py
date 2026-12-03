class Radio:
    def play(self):
        print("Playing the news")

class Phone:
    def play(self):
        print("Playing a song")

gadgets = [Radio(), Phone()]

for gadget in gadgets:
    gadget.play()
