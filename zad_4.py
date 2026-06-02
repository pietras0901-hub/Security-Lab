print("ZADANIE 4.1 i 4.5: Implementacja XOR ")

def xor_cipher(tekst, klucz):
    wynik_tekstowy = ""
    wynik_liczbowy = [] # Lista do podglądu na bajtach
    
    for i in range(len(tekst)):
        # 1. Pobieramy kod ASCII znaku tekstu i znaku klucza
        kod_znaku = ord(tekst[i])
        kod_klucza = ord(klucz[i % len(klucz)]) # Zapętlanie klucza
        
        # 2. Wykonujemy operację XOR (^)
        xor_wynik = kod_znaku ^ kod_klucza
        
        # 3. Zapisujemy wynik
        wynik_liczbowy.append(xor_wynik)
        wynik_tekstowy += chr(xor_wynik)
        
    return wynik_tekstowy, wynik_liczbowy

#  ZADANIE 4.2: Szyfrowanie INFORMATYKA 
tekst_jawny = "INFORMATYKA"
klucz = "X" # Używamy jednego znaku dla czytelności (ASCII 'X' = 88)

# Wywołanie funkcji
szyfrogram_txt, szyfrogram_bajty = xor_cipher(tekst_jawny, klucz)

print(f"Tekst jawny:     {tekst_jawny}")
print(f"Klucz:           {klucz}")
print(f"Szyfrogram (txt): {szyfrogram_txt}") 
# Uwaga: Wynik tekstowy może zawierać 'dziwne' znaki, dlatego drukujemy liczby:
print(f"Szyfrogram (dec): {szyfrogram_bajty}")


# ZADANIE 4.3: Odszyfrowanie wyniku
# XOR jest odwracalny: (A XOR B) XOR B = A
odszyfrowany_txt, odszyfrowany_bajty = xor_cipher(szyfrogram_txt, klucz)

print(f"\nOdszyfrowany:    {odszyfrowany_txt}")
print(f"Czy poprawny?    {'TAK' if odszyfrowany_txt == tekst_jawny else 'NIE'}")


# Wizualizacja "Bajt po Bajcie" (Zadanie 4.5)
print("\n--- Analiza Bajt po Bajcie (Dla pierwszych 3 liter) ---")
for i in range(3):
    znak = tekst_jawny[i]
    k = klucz[0]
    wynik = szyfrogram_bajty[i]
    print(f"Litera '{znak}' (kod {ord(znak)}) XOR Klucz '{k}' (kod {ord(k)}) = Wynik {wynik} (znak '{chr(wynik)}')")