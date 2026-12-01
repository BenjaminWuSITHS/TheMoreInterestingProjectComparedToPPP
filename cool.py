import pygame
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk
pygame.mixer.init()


playlist = [
    {
        "audio": "Audio",
        "image": "images",
    },
    {
        "audio": "weathergirl ft. Eleanor Forte 4",
        "image": "calude",
    },
    {
        "audio": "I LIKE LOUD THINGS",
        "image": "image02"
    },
    {
        "audio": "Obelisk of SOOO retro",
        "image": "image02"
    },
    {
        "audio": "inabakumori - Lagtrain (Vo. Kaai Yuki)",
        "image": "dolly"
    },
    {
        "audio": "Steal a brainrot (Epics)",
        "image": "why"
    },
    {
        "audio": "tiki tiki phonk",
        "image": "bestimage"
    },
    {
        "audio": "67 Funk (Sped Up)",
        "image": "67676767"
    },
    {
        "audio": "3 LAYER DIP STACK PHONK",
        "image": "dipstackphonk"
    },
    {
        "audio": "he took a bite of a boneless wing phonk",
        "image": "biteofbonelesswing"
    },
    {
        "audio": "OHIO FINAL BOSS - Funk",
        "image": "p"
    },
    {
        "audio": "RobTop - Geometry Dash Menu Theme 4",
        "image": "gd"
    },
    {
        "audio": "Sunflower x Bohemian Rhapsody x Verity x Misery x Funky ehh x gubby this, Gubby that x Rin tin tin",
        "image": "hgd"
    },
    {
        "audio": "Who I Am (Official Music Video)",
        "image": "whoiam"
    },
    {
        "audio": "Obby Fail 99 Times",
        "image": "roblox99"
    },
    {
        "audio": "LA PEACE FUNK",
        "image": "lapeace"
    },
    {
        "audio": "JUPITER KIDS",
        "image": "keyskeys"
    }
]

class gui:
    def __init__(self, root):
        self.root = root
        self.root.title("audio player")
        self.root.geometry("700x700")

        self.index = 0
        self.paused = False

        self.setui()
        self.play()

        self.checkaudiostatus()

    def setui(self):
        frame = ttk.Frame(self.root)
        frame.pack()
        self.title = ttk.Label(frame, text="")
        self.title.pack()
        self.img = ttk.Label(frame)
        self.img.pack()
        controls = ttk.Frame(frame)
        controls.pack()
        self.previous = ttk.Button(controls, text="Previous", command=self.previous_button)
        self.previous.pack()
        self.next = ttk.Button(controls, text="Next", command=self.next_button)
        self.next.pack()
        self.pause = ttk.Button(controls, text="pause", command = self.play_pause)
        self.pause.pack()

    def play(self):
        song = playlist[self.index]
        self.title.config(text=song["audio"])

        img = Image.open(f"{song['image']}.jpg")
        img = img.resize((500, 500), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(img)
        self.img.config(image=self.photo)

        pygame.mixer.music.load(f"{song['audio']}.mp3")
        pygame.mixer.music.play()
        self.paused = False
        self.pause.config(text="Pause")

    def play_pause(self):
        if self.paused == True:
            pygame.mixer.music.unpause()
            self.paused = False
            self.pause.config(text="Pause")
        else:
            pygame.mixer.music.pause()
            self.paused = True
            self.pause.config(text="Play")
  
    def next_button(self):
        self.index = (self.index + 1) % len(playlist)
        self.play()

    def previous_button(self):
        self.index = (self.index - 1) % len(playlist)
        self.play()

    def checkaudiostatus(self):
        if not pygame.mixer.music.get_busy() and not self.paused:
            self.next_button()
        self.root.after(1000, self.checkaudiostatus)


root = tk.Tk()
app = gui(root)
root.mainloop()



