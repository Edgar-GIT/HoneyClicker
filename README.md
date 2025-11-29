# 🍯 HoneyClicker

A **fanmade autoclicker** inspired by the Roblox game **Bee Swarm Simulator**, featuring integrated music and designed to be a better version of GS (Golden Switch).

---

## 🖼️ Preview

![HoneyClicker Preview](https://raw.githubusercontent.com/Edgar-GIT/HoneyClicker/main/imagens/bss.png)

---

## ✨ Features

✔ **Integrated Music System** - Background music from Bee Swarm Simulator  
✔ **Custom Bee Cursor** - Themed cursor design  
✔ **Sound Effects** - Audio feedback for actions  
✔ **Keyboard Shortcuts** - Quick control with function keys  
✔ **GUI Interface** - User-friendly graphical interface  
✔ **Customizable Click Interval** - Adjustable clicking speed  

---

## 🎮 Controls

| Key | Action |
|-----|--------|
| **F1** | Start clicking (stops music, plays sound) |
| **F2** | Pause clicking (resumes music, plays sound) |
| **F3** | Exit application (stops music, plays sound) |

### GUI Buttons

- **Start Clicking** - Begin autoclicking
- **Pause Clicking** - Pause autoclicking
- **Exit** - Close the application

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.7 or higher
- Windows OS (uses `winsound` for audio)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Edgar-GIT/HoneyClicker.git
cd HoneyClicker
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application

**Option A: Run from source**
```bash
python autoclicker_gui4.py
```

**Option B: Use the executable**
```bash
autoclicker_gui4.exe
```

---

## 📁 Project Structure

```
HoneyClicker/
├── autoclicker_gui4.py      # Main application file
├── autoclicker_gui4.exe     # Compiled executable
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── TUTORIAL.txt            # Usage instructions
├── imagens/                # Screenshots folder
│   └── bss.png             # Application preview
└── info/                   # Resources folder
    ├── bee_cursor.ico
    ├── bee_cursor.png
    ├── bee_swarm_background.png
    ├── musicbee.wav         # Background music
    ├── ragebee.wav          # Click sound effect
    └── vertopal.com_bee_cursor/
```

---

## 🎵 Music & Audio

The application includes:
- **Background Music**: Plays continuously while the clicker is paused
- **Click Sound**: Plays when starting/pausing/exiting
- All audio files are from the Bee Swarm Simulator soundtrack

---

## ⚙️ Configuration

You can modify the click interval in the code:

```python
click_interval = 0.1  # Time between clicks in seconds
```

---

## ⚠️ Disclaimer

This is a **fanmade project** created for educational purposes and personal use only. This tool is not affiliated with, endorsed by, or associated with Roblox Corporation or the Bee Swarm Simulator developers. Use responsibly and in accordance with the terms of service of any games or applications you use it with.

---

## 🧑‍💻 License

This project is intended for personal, educational, and non-commercial use.

You may:
✔ Modify the code  
✔ Learn from it  
✔ Use parts in other projects (non-commercial)

You may NOT:
❌ Sell the application  
❌ Claim it as your own creation  
❌ Use it for commercial purposes

---

## 🎯 Goals

This **fanmade autoclicker** aims to be a **better version of GS (Golden Switch)** with:
- Improved user interface
- Integrated music system
- Better performance
- Enhanced user experience

---

Enjoy your clicking! 🍯🐝✨
