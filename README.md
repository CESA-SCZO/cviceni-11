# Cvičení 11

**Klonování repozitáře:**
- Klávesa Windows + R -> cmd -> Enter
```
mkdir c:\SCZO_2026
cd C:\SCZO_2026
git clone https://cesta.ke.forked.git.repozitari
uv sync
```

**Úkol 1:**
- Načtěte obrázek sachovnice.png, převeďte do rozsahu 0-1 a na šedotónový. Obrázek zobrazte
- Pomocí Sobelových operátorů vytvořte obrazy zvýrazňující svislé a horizontální hrany.
- Vytvořte obrazy Ix2, Iy2, IxIy a vhodně je zobrazte
- Obrazy vyhlaďte gausovským filtrem s vhodně zvoleným parametrem sigma a zobrazte
- Procházejte celým obrazem a vypočtěte rohovou odezvu R pro každý pixel
- Matici vhodně naprahujte a zobrazte detekované rohy 


**Úkol 2:**
- Načtěte obrázky Santa_1.jpg a Santa_2.jpg, převeďte do rozsahu 0-1 a na šedotónový.
- Pomocí SIFT párujte odpovídající si význačné body 

**Závěr cvičení:**
```
git add .
git commit –m „message“
git push origin main
```
