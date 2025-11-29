import tkinter as tk
from pynput.mouse import Button, Controller as MouseController
from pynput import keyboard
import threading
import time
from PIL import Image, ImageTk
import winsound
import os
import sys

CURSOR_IMG = "bee_cursor.png"
CLICK_SOUND = "ragebee.wav"
BACKGROUND_MUSIC = "musicbee.wav"
BACKGROUND_IMG = "bee_swarm_background.png"

click_interval = 0.1
clicking = False
program_running = True
mouse = MouseController()

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def play_click_sound():
    def sound_thread():
        path = resource_path(CLICK_SOUND)
        winsound.PlaySound(path, winsound.SND_ASYNC | winsound.SND_FILENAME)
    threading.Thread(target=sound_thread, daemon=True).start()

def play_background_music():
    winsound.PlaySound(resource_path(BACKGROUND_MUSIC), winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)

def stop_background_music():
    winsound.PlaySound(None, winsound.SND_PURGE)

def start_clicking():
    global clicking
    clicking = True
    log_label.config(text="Status: Clicking...")

def stop_clicking():
    global clicking
    clicking = False
    log_label.config(text="Status: Paused")

def exit_program():
    global clicking, program_running
    clicking = False
    program_running = False
    stop_background_music()
    root.after(500, root.destroy)

def click_loop():
    while program_running:
        if clicking:
            try:
                mouse.click(Button.left, 1)
            except:
                pass
            time.sleep(click_interval)
        else:
            time.sleep(0.1)

def on_press(key):
    if key == keyboard.Key.f1:
        stop_background_music()
        winsound.PlaySound(resource_path(CLICK_SOUND), winsound.SND_FILENAME)
        start_clicking()
    elif key == keyboard.Key.f2:
        stop_clicking()
        winsound.PlaySound(resource_path(CLICK_SOUND), winsound.SND_FILENAME)
        play_background_music()
    elif key == keyboard.Key.f3:
        stop_background_music()
        winsound.PlaySound(resource_path(CLICK_SOUND), winsound.SND_FILENAME)
        exit_program()
        return False
 

def update_cursor_position():
    if program_running:
        x = root.winfo_pointerx() - root.winfo_rootx()
        y = root.winfo_pointery() - root.winfo_rooty()
        cursor_label.place(x=x, y=y)
        root.after(10, update_cursor_position)

root = tk.Tk()
root.title("Bee Swarm Autoclicker")
root.geometry("400x300")
root.resizable(False, False)
root.config(cursor="none")

if os.path.exists(resource_path(BACKGROUND_IMG)):
    bg_img = Image.open(resource_path(BACKGROUND_IMG)).resize((400, 300))
    bg_photo = ImageTk.PhotoImage(bg_img)
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

frame = tk.Frame(root, bg="#ffff88", bd=4)
frame.place(relx=0.5, rely=0.5, anchor="center")

title = tk.Label(frame, text="🐝 AutoClicker", font=("Arial", 16, "bold"), bg="#ffff00", fg="black", width=25)
title.pack(pady=5)

btn_style = {"font": ("Arial", 11), "bg": "#ffeb3b", "fg": "black", "width": 20}
tk.Button(frame, text="Start Clicking", command=start_clicking, **btn_style).pack(pady=3)
tk.Button(frame, text="Pause Clicking", command=stop_clicking, **btn_style).pack(pady=3)
tk.Button(frame, text="Exit", command=exit_program, **btn_style).pack(pady=3)

log_label = tk.Label(frame, text="Status: Waiting...", font=("Arial", 10), bg="#ffff88", fg="black")
log_label.pack(pady=5)

cursor_img = Image.open(resource_path(CURSOR_IMG))
cursor_photo = ImageTk.PhotoImage(cursor_img)
cursor_label = tk.Label(root, image=cursor_photo, borderwidth=0)
cursor_label.place(x=0, y=0)

update_cursor_position()

click_thread = threading.Thread(target=click_loop, daemon=True)
click_thread.start()

keyboard_listener = keyboard.Listener(on_press=on_press)
keyboard_listener.start()

play_background_music()

root.mainloop()
