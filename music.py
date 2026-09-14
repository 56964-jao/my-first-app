ipod-cli-player/
│
├── assets/
│   └── demo.gif             # (Optional) ภาพตัวอย่างหน้าจอตอนเล่น
├── music/
│   └── .gitkeep             # โฟลเดอร์สำหรับใส่ไฟล์ .mp3
├── .gitignore               # ซ่อนไฟล์ที่ไม่ต้องการ commit ขึ้น git
├── LICENSE                  # สิทธิ์การใช้งานโปรเจกต์ (MIT)
├── README.md                # เอกสารอธิบายโปรเจกต์สำหรับ GitHub
├── requirements.txt         # ไฟล์ระบุ Dependencies
└── main.py                  # ซอร์สโค้ดหลักของโปรแกรม
  import os
import sys
import pygame
from pynput import keyboard

# กำหนด Path ของเพลง (เปลี่ยนเป็น Path โฟลเดอร์ของคุณได้)
MUSIC_DIR = "./music"

class IPodCLI:
    def __init__(self):
        pygame.mixer.init()
        self.playlist = self.load_music()
        self.current_index = 0
        self.is_playing = False
        self.is_paused = False
        self.state = "MENU"  # สถานะหน้าจอ: MENU หรือ NOW_PLAYING

    def load_music(self):
        """โหลดรายการไฟล์ .mp3 จากโฟลเดอร์ music"""
        if not os.path.exists(MUSIC_DIR):
            os.makedirs(MUSIC_DIR)
        files = [f for f in os.listdir(MUSIC_DIR) if f.endswith('.mp3')]
        return files if files else ["Sample_Song_1.mp3", "Sample_Song_2.mp3"]

    def render(self):
        """แสดงผล UI หน้าจอ iPod บน Terminal"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("┌──────────────────────────────────┐")
        print("│            iPod CLI              │")
        print("├──────────────────────────────────┤")

        if self.state == "MENU":
            print("│  --- MUSIC LIBRARY ---           │")
            if not self.playlist:
                print("│  No .mp3 files found in /music   │")
            else:
                for i, track in enumerate(self.playlist):
                    prefix = "► " if i == self.current_index else "  "
                    # ตัดความยาวชื่อเพลงหากยาวเกินไป
                    display_name = track[:26] + ".." if len(track) > 28 else track
                    print(f"│ {prefix}{display_name:<28} │")
            print("├──────────────────────────────────┤")
            print("│ [W/S] Navigate | [Enter] Select  │")

        elif self.state == "NOW_PLAYING":
            current_track = self.playlist[self.current_index]
            status = "▶ PLAYING" if self.is_playing else "❚❚ PAUSED "
            print(f"│ Status: {status:<24} │")
            print("│                                  │")
            print(f"│ Title : {current_track[:22]:<24} │")
            print("│                                  │")
            print("│ ♫ [■■■■■■■■■■■□□□□□□□□] 01:45    │")
            print("├──────────────────────────────────┤")
            print("│ [Space] Play/Pause | [Esc] Menu  │")

        print("└──────────────────────────────────┘")

    def play_current_track(self):
        """เล่นเพลงที่เลือกอยู่"""
        track_path = os.path.join(MUSIC_DIR, self.playlist[self.current_index])
        if os.path.exists(track_path):
            pygame.mixer.music.load(track_path)
            pygame.mixer.music.play()
            self.is_playing = True
            self.is_paused = False
            self.state = "NOW_PLAYING"
        else:
            # กรณีไม่มีไฟล์จริง (โหมด Mock)
            self.is_playing = True
            self.state = "NOW_PLAYING"

    def toggle_play_pause(self):
        """สลับสถานะ เล่น/หยุดเพลง"""
        if self.is_playing:
            pygame.mixer.music.pause()
            self.is_playing = False
            self.is_paused = True
        elif self.is_paused:
            pygame.mixer.music.unpause()
            self.is_playing = True
            self.is_paused = False

    def on_press(self, key):
        """จัดการ Event การกดแป้นพิมพ์"""
        try:
            if self.state == "MENU":
                if key.char == 'w' and self.current_index > 0:
                    self.current_index -= 1
                elif key.char == 's' and self.current_index < len(self.playlist) - 1:
                    self.current_index += 1
            elif self.state == "NOW_PLAYING":
                if key == keyboard.Key.space:
                    self.toggle_play_pause()
        except AttributeError:
            if key == keyboard.Key.enter and self.state == "MENU":
                self.play_current_track()
            elif key == keyboard.Key.esc and self.state == "NOW_PLAYING":
                self.state = "MENU"

        self.render()

    def start(self):
        self.render()
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()

if __name__ == "__main__":
    ipod = IPodCLI()
    ipod.start()
  pygame>=2.5.0
pynput>=1.7.6
