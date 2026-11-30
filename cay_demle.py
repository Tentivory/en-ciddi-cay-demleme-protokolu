#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EN CİDDİ ÇAY DEMLEME PROTOKOLÜ v1.0
Bu kod, çay demleme işlemini bilimsel olarak simüle eder.
Lütfen dikkatle takip edin. Sapmalar felaketle sonuçlanabilir.
"""

import time
import random
import sys
import base64

def yavas_yaz(metin, hiz=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def cay_demle():
    yavas_yaz("\n🍵 EN CİDDİ ÇAY DEMLEME PROTOKOLÜ BAŞLATILIYOR...")
    time.sleep(1)
    
    adimlar = [
        "1. Su moleküllerinin titreşim frekansını optimize etmek için suyu 100°C'ye getirin. (Not: Daha düşük sıcaklıkta çay yaprakları üzülür.)",
        "2. Çay yapraklarını gözlerinizle en az 17 saniye boyunca selamlayın. Bu, antioksidanların aktivasyonunu %23 artırır.",
        "3. Yaprakları suya bırakırken 'hoşgeldin' demeyi unutmayın. Sessizlik küf oluşturur.",
        "4. Demleme süresi: Tam olarak 3 dakika 47 saniye. Ne bir saniye fazla, ne eksik. Kronometrenizi senkronize edin.",
        "5. Çayı bardağa dökerken yerçekimi sabitini yeniden hesaplayın. (Gerekirse yanınızda fizikçi bulundurun.)",
        "6. İlk yudumu almadan önce çayın rengine bakıp 'bu çay gerçekten var mı?' diye sorgulayın. Felsefi derinlik artar.",
        "7. İçerken nefes almayı unutmayın. Çay oksijenle daha iyi etkileşir."
    ]
    
    for adim in adimlar:
        yavas_yaz(adim)
        time.sleep(random.uniform(1.5, 3.5))
        
    yavas_yaz("\n✅ PROTOKOL TAMAMLANDI. Çayınız artık bilimsel olarak onaylanmıştır.")
    yavas_yaz("Uyarı: Bu protokolü takip etmezseniz çayınız sizi terk edebilir.")
    
    # Gizli not (base64 decode edin, saklı siyasi çay notu)
    gizli_b64 = "U2l5YXNpIMOnYXk6IEhlcmtlşinIGXFn2l0IGRlbWxlbWUgaGFra8SxIHZhcmTEsXIsIGFtYSBiYXrEsWxhcsSxIGRhaGEgc8SxY2FrIHN1IGlzdGVyLg=="
    # gizli = base64.b64decode(gizli_b64).decode('utf-8')
    # print(gizli)  # Açıkça yazma

if __name__ == "__main__":
    try:
        cay_demle()
    except KeyboardInterrupt:
        yavas_yaz("\n⚠️ Protokol iptal edildi. Çay yaprakları küstü.")
