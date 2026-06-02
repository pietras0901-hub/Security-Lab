import time

# KONFIGURACJA ALFABETU (Zadanie 1.6) 
# Definiujemy polski alfabet (małe i wielkie litery)
# Standardowo: 35 znaków (wliczając Q, V, X, które są na klawiaturze)
MALE_PL = "aąbcćdeęfghijklłmnńoópqrsśtuvwxyzźż"
DUZE_PL = "AĄBCĆDEĘFGHIJKLŁMNŃOÓPQRSŚTUVWXYZŹŻ"
DLUGOSC_ALFABETU = len(MALE_PL)

# ZADANIE 1.1: Implementacja funkcji 
def cezar(tekst, klucz):
    wynik = ""
    for znak in tekst:
        if znak in MALE_PL:
            index = MALE_PL.find(znak)
            nowy_index = (index + klucz) % DLUGOSC_ALFABETU
            wynik += MALE_PL[nowy_index]
        elif znak in DUZE_PL:
            index = DUZE_PL.find(znak)
            nowy_index = (index + klucz) % DLUGOSC_ALFABETU
            wynik += DUZE_PL[nowy_index]
        else:
            wynik += znak # Znaki specjalne (spacja, kropka) bez zmian
    return wynik

print("ZADANIE 1.2 i 1.3: Szyfrowanie i Odszyfrowanie ")
#  Zaszyfruj tekst: INFORMATYKA JEST SUPER z przesunięciem k=3
tekst_jawny = "INFORMATYKA JEST SUPER"
klucz = 3
szyfrogram = cezar(tekst_jawny, klucz)
print(f"Tekst jawny:  {tekst_jawny}")
print(f"Szyfrogram:   {szyfrogram}")

# Odszyfruj go, używając k=-3
odszyfrowany = cezar(szyfrogram, -klucz)
print(f"Odszyfrowany: {odszyfrowany}")


print("\n ZADANIE 1.4 i 1.5: Atak Brute-Force ")
# Pętla wypisująca wszystkie przesunięcia
print("Próba łamania szyfru (szukamy sensownego tekstu):")
tekst_do_lamania = szyfrogram

for k in range(1, DLUGOSC_ALFABETU):
    # Odszyfrowywanie to przesunięcie o -k
    proba = cezar(tekst_do_lamania, -k)
    print(f"Przesunięcie {k}: {proba}")
    # [cite: 9] Wskaż wynik (Student ocenia wzrokowo)
    if proba == tekst_jawny:
        print(f"^^^ TO JEST SENSOWNY WYNIK (Klucz={k}) ^^^")


print("\n ZADANIE 1.6 i 1.7: Polskie znaki i akapit ")
#  Zaszyfruj cały akapit z polskimi znakami
akapit = "Zażółć gęślą jaźń. Kryptografia to nauka o utajnianiu informacji."
klucz_pl = 5
akapit_szyfr = cezar(akapit, klucz_pl)
akapit_odszyfr = cezar(akapit_szyfr, -klucz_pl)

print(f"Oryginał: {akapit}")
print(f"Szyfr:    {akapit_szyfr}")
print(f"Powrót:   {akapit_odszyfr}")


print("\n--- ZADANIE 1.8: Pomiar czasu Brute-Force ---")
#  Zmierz czas wykonania brute-force dla tekstów różnej długości
dlugosci = [10, 100, 1000, 100000]

for n in dlugosci:
    # Generujemy losowy tekst o długości n (same litery A)
    tekst_testowy = "A" * n
    
    start_time = time.time()
    
    # Symulacja ataku: sprawdzamy wszystkie możliwe klucze
    for k in range(DLUGOSC_ALFABETU):
        _ = cezar(tekst_testowy, -k)
        
    end_time = time.time()
    czas = end_time - start_time
    
    print(f"Długość tekstu: {n:7} znaków | Czas ataku: {czas:.6f} sekundy")

