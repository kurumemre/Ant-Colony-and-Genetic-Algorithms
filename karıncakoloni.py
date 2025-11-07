#Emre KURUM(200255026) ve Serhat ÇAVDAR(190255026)
import numpy as np

# Örnek bir graf
mesafeler = np.array([
    [0, 2, 2, 5, 7],
    [2, 0, 4, 8, 2],
    [2, 4, 0, 1, 3],
    [5, 8, 1, 0, 2],
    [7, 2, 3, 2, 0]
])

dugum_sayisi = mesafeler.shape[0]
feromonlar = np.ones((dugum_sayisi, dugum_sayisi))  # Başlangıç feromon miktarları
karinca_sayisi = 5
iterasyon_sayisi = 50
buharlasma_orani = 0.5
alpha = 1  # Feromonun etkisi
beta = 2   # Mesafenin etkisi
def sonraki_dugum_sec(guncel_dugum, ziyaret_edilenler):
    olasiliklar = []
    for j in range(dugum_sayisi):
        if j not in ziyaret_edilenler:
            tau = feromonlar[guncel_dugum, j] ** alpha
            eta = (1 / mesafeler[guncel_dugum, j]) ** beta
            olasiliklar.append(tau * eta)
        else:
            olasiliklar.append(0)
    olasiliklar = olasiliklar / np.sum(olasiliklar)
    sonraki_dugum = np.random.choice(range(dugum_sayisi), p=olasiliklar)
    return sonraki_dugum

def cozum_olustur():
    cozumler = []
    for _ in range(karinca_sayisi):
        guncel_dugum = np.random.randint(dugum_sayisi)
        ziyaret_edilenler = [guncel_dugum]
        while len(ziyaret_edilenler) < dugum_sayisi:
            sonraki_dugum = sonraki_dugum_sec(guncel_dugum, ziyaret_edilenler)
            ziyaret_edilenler.append(sonraki_dugum)
            guncel_dugum = sonraki_dugum
        cozumler.append(ziyaret_edilenler)
    return cozumler
def feromonlari_guncelle(cozumler, mesafeler):
    global feromonlar
    feromonlar = feromonlar * (1 - buharlasma_orani)
    for cozum in cozumler:
        maliyet = maliyet_hesapla(cozum, mesafeler)
        for i in range(dugum_sayisi - 1):
            feromonlar[cozum[i], cozum[i+1]] += 1.0 / maliyet
        feromonlar[cozum[-1], cozum[0]] += 1.0 / maliyet

def maliyet_hesapla(cozum, mesafeler):
    maliyet = 0
    for i in range(dugum_sayisi - 1):
        maliyet += mesafeler[cozum[i], cozum[i+1]]
    maliyet += mesafeler[cozum[-1], cozum[0]]
    return maliyet
en_iyi_cozum = None
en_iyi_maliyet = float('inf')

for iterasyon in range(iterasyon_sayisi):
    cozumler = cozum_olustur()
    feromonlari_guncelle(cozumler, mesafeler)
    
    for cozum in cozumler:
        maliyet = maliyet_hesapla(cozum, mesafeler)
        if maliyet < en_iyi_maliyet:
            en_iyi_maliyet = maliyet
            en_iyi_cozum = cozum
    
    print(f"Iterasyon {iterasyon+1}: En iyi maliyet = {en_iyi_maliyet}")

print("Bulunan en iyi cozum:", en_iyi_cozum)
print("En iyi cozum maliyeti:", en_iyi_maliyet)
