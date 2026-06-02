# ZADANIE 5: Własny Szyfr 

def szyfruj(tekst, klucz):
    # KROK 1: Przestawienie - odwracamy tekst wspak
    odwrocony_tekst = tekst[::-1]
    
    # KROK 2: Podstawienie - zmieniamy litery w zależności od długości klucza
    przesuniecie = len(klucz)
    wynik = ""
    
    for znak in odwrocony_tekst:
        # Zamieniamy znak na liczbę, dodajemy przesunięcie i zamieniamy z powrotem na znak
        nowy_znak = chr(ord(znak) + przesuniecie)
        wynik += nowy_znak
        
    return wynik

def odszyfruj(szyfrogram, klucz):
    # Musimy wykonać operacje w odwrotnej kolejności
    
    przesuniecie = len(klucz)
    tekst_tymczasowy = ""
    
    # KROK 1: Cofamy podstawienie (odejmujemy długość klucza)
    for znak in szyfrogram:
        stary_znak = chr(ord(znak) - przesuniecie)
        tekst_tymczasowy += stary_znak
        
    # KROK 2: Cofamy przestawienie 
    oryginal = tekst_tymczasowy[::-1]
    
    return oryginal

# TESTOWANIE 

wiadomosc = "KRYPTOGRAFIA JEST CIEKAWA"
moj_klucz = "TAJNE" # Długość to 5 znaków

print("--- WYNIKI MOJEGO SZYFRU ---")
print(f"1. Tekst jawny: {wiadomosc}")

# Szyfrowanie
zaszyfrowane = szyfruj(wiadomosc, moj_klucz)
print(f"2. Zaszyfrowane: {zaszyfrowane}")

# Sprawdzenie
odszyfrowane = odszyfruj(zaszyfrowane, moj_klucz)
print(f"3. Odszyfrowane: {odszyfrowane}")

# Wynik
if wiadomosc == odszyfrowane:
    print("STATUS: Działa! Tekst został poprawnie odtworzony.")
else:
    print("STATUS: Błąd coś poszło nie tak.")