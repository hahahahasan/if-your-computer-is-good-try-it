import threading
import random
import time
import os

# 🎨 Terminali ASCII glitch ile doldur
def terminal_spam():
    colors = ['\033[91m', '\033[92m', '\033[93m', '\033[94m', '\033[95m']
    while True:
        glitch = random.choice(colors) + "█" * random.randint(100, 200) + '\033[0m'
        print(glitch)
        time.sleep(0.01)

# 🔥 CPU'yu %100'e uçuran fonksiyon
def cpu_burn():
    while True:
        x = 0
        while x < 10**7:
            x += 1

# 🧠 RAM spam (isteğe bağlı, yorum satırı)
# def ram_spam():
#     junk = []
#     for _ in range(1000000):
#         junk.append("█" * 1000000)

# 🔁 Thread'leri başlat
for _ in range(os.cpu_count()):
    threading.Thread(target=cpu_burn, daemon=True).start()

threading.Thread(target=terminal_spam, daemon=True).start()
# threading.Thread(target=ram_spam, daemon=True).start()  # RAM boss'u istersen aç

# 🕒 Sonsuz bekleme
while True:
    time.sleep(1)
