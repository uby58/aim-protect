import pyautogui
import keyboard
import json
import time

# Kaydedilecek pattern listesi
patterns = []
current_pattern = []
recording = False

print("=" * 50)
print("RECOIL PATTERN KAYDEDİCİ")
print("=" * 50)
print("\nNasıl Kullanılır:")
print("1. 'SPACE' tuşuna bas ve basılı tut")
print("2. Mouse'u aşağı doğru çiz (recoil kompanzasyonu gibi)")
print("3. 'SPACE' tuşunu bırak")
print("4. Bunu 100 kere tekrarla")
print("5. 'ESC' tuşuna basarak bitir")
print("\nHazır olduğunda SPACE'e bas...")
print("=" * 50)

def on_space_press():
    global recording, current_pattern
    if not recording:
        recording = True
        current_pattern = []
        print(f"\n[{len(patterns) + 1}] Kayıt başladı... (Mouse'u hareket ettir)")

def on_space_release():
    global recording, current_pattern, patterns
    if recording and len(current_pattern) > 0:
        patterns.append(current_pattern.copy())
        recording = False
        print(f"✓ Kayıt tamamlandı! ({len(current_pattern)} nokta) - Toplam: {len(patterns)} pattern")
        current_pattern = []

# Klavye dinleyicileri
keyboard.on_press_key('space', lambda _: on_space_press())
keyboard.on_release_key('space', lambda _: on_space_release())

# Mouse pozisyonunu sürekli kontrol et
last_pos = pyautogui.position()
start_time = time.time()

try:
    while True:
        if keyboard.is_pressed('esc'):
            break
        
        if recording:
            current_pos = pyautogui.position()
            # Eğer mouse hareket ettiyse kaydet
            if current_pos != last_pos:
                # Başlangıç noktasından farkı al
                if len(current_pattern) == 0:
                    start_pos = current_pos
                    current_pattern.append((0, 0))  # Başlangıç noktası
                else:
                    prev_pos = last_pos
                    dx = current_pos[0] - prev_pos[0]
                    dy = current_pos[1] - prev_pos[1]
                    current_pattern.append((dx, dy))
                
                last_pos = current_pos
        else:
            last_pos = pyautogui.position()
        
        time.sleep(0.005)  # 5ms bekle (daha az nokta, daha büyük adımlar)

except KeyboardInterrupt:
    print("\n\nProgram durduruldu!")

# Kaydet
if len(patterns) > 0:
    with open('recoil_patterns.json', 'w') as f:
        json.dump(patterns, f, indent=2)
    print(f"\n✅ {len(patterns)} adet pattern 'recoil_patterns.json' dosyasına kaydedildi!")
    print("\nŞimdi 'recoil_player.py' programını çalıştırabilirsin!")
else:
    print("\n⚠️ Hiç pattern kaydedilmedi!")

print("\nProgram kapatılıyor...")
time.sleep(2)