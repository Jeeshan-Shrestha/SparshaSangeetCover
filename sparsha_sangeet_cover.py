import tkinter as tk
import pygame
import time
import threading
import re
"""
this shit was pain to write,
the code itself is very simple, 
but manually defining the timestamp 
took me century,
never making this shit again 😭😭😭

"""
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
AUDIO_FILE = "song.wav"
pygame.mixer.music.load(AUDIO_FILE)

def parse_lrc(file_path):
    pattern = re.compile(r'\[(\d+):(\d+\.\d+)\](.*)')
    lyrics = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            match = pattern.match(line)
            if match:
                minutes = int(match.group(1))
                seconds = float(match.group(2))
                timestamp = minutes * 60 + seconds
                text = match.group(3).strip()
                lyrics.append((timestamp, text))
    lyrics.sort(key=lambda x: x[0])
    return lyrics

lyrics_list = parse_lrc("lyrics.lrc")

root = tk.Tk()
root.title("Lyrics Player")
root.geometry("600x400")

lyrics_box = tk.Text(root, wrap=tk.WORD, font=("Consolas", 14), bg="black", fg="white")
lyrics_box.pack(expand=True, fill="both")

for _, text in lyrics_list:
    lyrics_box.insert(tk.END, text + "\n")

lyrics_box.config(state=tk.DISABLED)

controls = tk.Frame(root)
controls.pack(pady=5)

def play():
    pygame.mixer.music.stop()
    pygame.mixer.music.play()
    threading.Thread(target=update_lyrics, daemon=True).start()

def pause():
    pygame.mixer.music.pause()

def resume():
    pygame.mixer.music.unpause()

def stop():
    pygame.mixer.music.stop()

tk.Button(controls, text="▶ Play", command=play).pack(side="left", padx=5)
tk.Button(controls, text="⏸ Pause", command=pause).pack(side="left", padx=5)
tk.Button(controls, text="⏵ Resume", command=resume).pack(side="left", padx=5)
tk.Button(controls, text="⏹ Stop", command=stop).pack(side="left", padx=5)

def update_lyrics():
    lyrics_box.config(state=tk.NORMAL)
    while pygame.mixer.music.get_busy():
        current_time = pygame.mixer.music.get_pos() / 1000  
        for i, (ts, text) in enumerate(lyrics_list):
            if current_time < ts:
                index = max(0, i-1)
                break
        else:
            index = len(lyrics_list) - 1

        lyrics_box.tag_remove("highlight", "1.0", tk.END)
        start = f"{index+1}.0"
        end = f"{index+1}.end"
        lyrics_box.tag_add("highlight", start, end)
        lyrics_box.tag_config("highlight", background="yellow", foreground="black")
        lyrics_box.see(start)
        time.sleep(0.1)
    lyrics_box.config(state=tk.DISABLED)

root.mainloop()