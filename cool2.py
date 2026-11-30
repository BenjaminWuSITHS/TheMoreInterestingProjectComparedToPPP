import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageDraw
import pygame

# i told ai to make the ui 70x better, make no mistakes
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
]



class AudioPlayerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Audio Player")
        self.root.geometry("600x620")
        self.root.configure(bg="#121212")
        self.root.resizable(False, False)
        
        self.index = 0
        self.paused = False
        
        self.setup_styles()
        self.setui()
        
        if playlist:
            self.play()
            self.checkaudiostatus()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        self.bg_color = "#121212"
        self.card_color = "#1E1E1E"
        self.accent_color = "#1DB954"
        self.accent_hover = "#1ED760"
        self.text_color = "#FFFFFF"
        self.subtext_color = "#B3B3B3"

        self.style.configure("TFrame", background=self.bg_color)
        
        self.style.configure(
            "Title.TLabel", 
            background=self.bg_color, 
            foreground=self.text_color, 
            font=("Helvetica", 18, "bold")
        )
        
        self.style.configure(
            "Sub.TLabel", 
            background=self.bg_color, 
            foreground=self.subtext_color, 
            font=("Helvetica", 11)
        )
        self.style.configure(
            "Control.TButton",
            background="#282828",
            foreground=self.text_color,
            font=("Helvetica", 11, "bold"),
            borderwidth=0,
            padding=(18, 12)
        )
        self.style.map(
            "Control.TButton",
            background=[("active", "#3E3E3E")]
        )

        self.style.configure(
            "Play.TButton",
            background=self.accent_color,
            foreground="#000000",
            font=("Helvetica", 12, "bold"),
            borderwidth=0,
            padding=(28, 12)
        )
        self.style.map(
            "Play.TButton",
            background=[("active", self.accent_hover)]
        )

    def setui(self):
        main_frame = ttk.Frame(self.root, padding=30)
        main_frame.pack(expand=True, fill="both")

        self.img_label = tk.Label(main_frame, bg=self.bg_color, bd=0)
        self.img_label.pack(pady=(10, 25))

        # Song Title & Track Counter
        self.title_label = ttk.Label(main_frame, text="No Song Loaded", style="Title.TLabel", anchor="center")
        self.title_label.pack(fill="x", pady=(0, 5))

        self.status_label = ttk.Label(main_frame, text="Ready", style="Sub.TLabel", anchor="center")
        self.status_label.pack(fill="x", pady=(0, 30))

        controls = ttk.Frame(main_frame)
        controls.pack(pady=10)

        self.previous_btn = ttk.Button(
            controls, text="⏮ Prev", style="Control.TButton", command=self.previous_button, cursor="hand2"
        )
        self.previous_btn.pack(side="left", padx=8)

        self.pause_btn = ttk.Button(
            controls, text="⏸ Pause", style="Play.TButton", command=self.play_pause, cursor="hand2"
        )
        self.pause_btn.pack(side="left", padx=8)

        self.next_btn = ttk.Button(
            controls, text="Next ⏭", style="Control.TButton", command=self.next_button, cursor="hand2"
        )
        self.next_btn.pack(side="left", padx=8)

    def make_rounded_image(self, image_path, size=(320, 320), radius=25):
        img = Image.open(image_path).convert("RGBA")
        img = img.resize(size, Image.Resampling.LANCZOS)
        
        mask = Image.new("L", size, 0)
        draw = ImageDraw.Draw(mask)
        draw.rounded_rectangle([(0, 0), size], radius=radius, fill=255)
        
        img.putalpha(mask)
        return ImageTk.PhotoImage(img)

    def play(self):
        song = playlist[self.index]
        
        clean_title = song["audio"].replace("_", " ").title()
        self.title_label.config(text=clean_title)
        self.status_label.config(text=f"Track {self.index + 1} of {len(playlist)}")
        
        self.photo = self.make_rounded_image(f"{song['image']}.jpg")
        self.img_label.config(image=self.photo)
        
        pygame.mixer.music.load(f"{song['audio']}.mp3")
        pygame.mixer.music.play()
        self.paused = False
        self.pause_btn.config(text="⏸ Pause")

    def play_pause(self):
        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
            self.pause_btn.config(text="⏸ Pause")
            self.status_label.config(text=f"Track {self.index + 1} of {len(playlist)}")
        else:
            pygame.mixer.music.pause()
            self.paused = True
            self.pause_btn.config(text="▶ Play")
            self.status_label.config(text="Paused")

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

if __name__ == "__main__":
    root = tk.Tk()
    app = AudioPlayerGUI(root)
    root.mainloop()
