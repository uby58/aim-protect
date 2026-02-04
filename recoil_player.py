import pyautogui
import json
import random
import time
from pynput import mouse, keyboard as kb

# Pattern'ları yükle
try:
    with open('recoil_patterns.json', 'r') as f:
        patterns = json.load(f)
    print(f"✅ {len(patterns)} adet pattern yüklendi!")
except FileNotFoundError:
    print("❌ 'recoil_patterns.json' bulunamadı!")
    print("Önce 'recoil_recorder.py' programını çalıştırıp pattern kaydet!")
    exit()

print("\n" + "=" * 50)
print("RECOIL KOMPANZASYON OYNATICI")
print("=" * 50)
print("\nAYARLAR:")
print("- Tetikleyici tuş: SOL MOUSE TUŞU (Basılı tutun)")
print("- Kapatma tuşu: F10")
print("\nProgram aktif! Oyuna geç ve ateş et...")
print("Kapatmak için F10'a bas")
print("=" * 50)

pyautogui.PAUSE = 0
active = True
mouse_pressed = False
mouse_press_time = 0  # Ne zaman basıldığını kaydet
applying_pattern = False
MIN_HOLD_TIME = 0.2  # En az 0.2 saniye basılı tutmalı (bu süreyi değiştirebilirsin)

def apply_pattern():
    """Rastgele bir pattern seç ve uygula"""
    global applying_pattern
    
    if applying_pattern:  # Zaten bir pattern uygulanıyorsa tekrar başlatma
        return
    
    applying_pattern = True
    pattern = random.choice(patterns)
    
    # Pattern'i maksimum 30 noktaya sınırla (performans için)
    if len(pattern) > 30:
        # Her 2. noktayı al (optimize et)
        pattern = pattern[::2][:30]
    
    for i, (dx, dy) in enumerate(pattern):
        # Her 5 adımda bir kontrol et
        if i % 5 == 0 and not mouse_pressed:
            print("✋ Tuş bırakıldı - Pattern durdu")
            break
        
        if not active:
            break
            
        pyautogui.moveRel(dx, dy, duration=0)
        time.sleep(0.003)
    
    applying_pattern = False

def on_click(x, y, button, pressed):
    """Mouse tıklaması algıla"""
    global mouse_pressed, mouse_press_time
    if button == mouse.Button.left:
        if pressed:
            mouse_pressed = True
            mouse_press_time = time.time()  # Basıldığı anı kaydet
            print("🎯 Sol tuş basıldı - Bekleniyor...")
        else:
            mouse_pressed = False
            print("✋ Sol tuş bırakıldı")

def on_press(key):
    """Klavye tuşu algıla"""
    global active
    try:
        if key == kb.Key.f10:
            active = False
            print("\n\n🛑 Program durduruldu!")
            return False
    except:
        pass

# Mouse ve klavye dinleyicilerini başlat
mouse_listener = mouse.Listener(on_click=on_click)
keyboard_listener = kb.Listener(on_press=on_press)

mouse_listener.start()
keyboard_listener.start()

print("\n✅ Dinleyiciler aktif!")

# Ana döngü
try:
    last_apply_time = 0
    pattern_started = False
    
    while active:
        current_time = time.time()
        
        # Eğer mouse basılıysa ve yeterince süre geçtiyse
        if mouse_pressed:
            hold_duration = current_time - mouse_press_time
            
            # İlk kez minimum süreyi geçtiğinde bildir
            if hold_duration >= MIN_HOLD_TIME and not pattern_started:
                print(f"✅ {MIN_HOLD_TIME} saniye tutuldu - Pattern başladı!")
                pattern_started = True
            
            # Minimum süre geçtiyse pattern uygula
            if hold_duration >= MIN_HOLD_TIME and not applying_pattern:
                if current_time - last_apply_time >= 0.1:
                    apply_pattern()
                    last_apply_time = current_time
        else:
            pattern_started = False  # Tuş bırakıldığında sıfırla
        
        time.sleep(0.01)
        
except KeyboardInterrupt:
    print("\n\nProgram durduruldu!")

mouse_listener.stop()
keyboard_listener.stop()

print("\nProgram kapatıldı.")