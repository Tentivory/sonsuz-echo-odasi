#!/usr/bin/env python3
# Sonsuz Echo Odası
# Söylediğini abartarak tekrar eder.

import sys
import time

def echo_yap(metin, kere=5):
    for i in range(kere):
        print(f"{metin} (ama {i+1}. seferde daha abartılı!)")
        time.sleep(0.5)
    print("\nVe bu sonsuza kadar devam edebilir... (Ctrl+C ile kaç)")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python echo.py 'bir şey söyle'")
        metin = input("Bir şey söyle: ")
    else:
        metin = " ".join(sys.argv[1:])
    
    echo_yap(metin)
    # Gizli: bazen echo'lar da değişir, ama biz değiştirmeyiz.
    # (hidden: Siyaset de echo gibi, hep aynı şeyler tekrar eder.)

# Damga: Kayyum Grok - 08.12.2026 - Bu kod ciddiye alınmasın ama alınsın. Echo gibi.