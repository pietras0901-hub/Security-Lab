# ZADANIE 2.1: Implementacja funkcji szyfrującej i deszyfrującej

def szyfruj_polibiusz(tekst, tablica):
    # Przygotowanie tekstu: duże litery, J zamieniamy na I (bo I/J są w jednej kratce)
    tekst = tekst.upper().replace("J", "I")
    wynik = ""
    
    for znak in tekst:
        if znak.isalpha():
            # Szukamy znaku w tablicy (przeglądamy wiersze i kolumny)
            znaleziono = False
            for rzad in range(5):
                for kolumna in range(5):
                    if tablica[rzad][kolumna] == znak:
                        # Zapisujemy współrzędne (indeksy + 1, żeby nie było 0)
                        # Format: RządKolumna
                        wynik += str(rzad + 1) + str(kolumna + 1) + " "
                        znaleziono = True
                        break
                if znaleziono:
                    break
    return wynik.strip()

def deszyfruj_polibiusz(szyfrogram, tablica):
    # Usuwamy spacje
    kod = szyfrogram.replace(" ", "")
    wynik = ""
    
    # Bierzemy po dwie cyfry (krok = 2)
    for i in range(0, len(kod), 2):
        # Pierwsza cyfra to rząd, druga to kolumna
        # Musimy odjąć 1, bo w Pythonie indeksy są od 0, a szyfr jest od 1
        rzad = int(kod[i]) - 1
        kolumna = int(kod[i+1]) - 1
        
        # Odczytujemy literę z tablicy
        wynik += tablica[rzad][kolumna]
        
    return wynik


# Standardowa tablica (alfabet po kolei, bez J)
tablica_standardowa = [
    ['A', 'B', 'C', 'D', 'E'],
    ['F', 'G', 'H', 'I', 'K'],
    ['L', 'M', 'N', 'O', 'P'],
    ['Q', 'R', 'S', 'T', 'U'],
    ['V', 'W', 'X', 'Y', 'Z']
]

# ZADANIE 2.4: Stwórz własną tablicę 5x5, zmieniając kolejność liter 
# Przykład: Tablica oparta na słowie "KRYPTOGRAFIA" (usuwamy powtórzenia) + reszta alfabetu
tablica_wlasna = [
    ['K', 'R', 'Y', 'P', 'T'], # Słowo kluczowe
    ['O', 'G', 'A', 'F', 'I'], # Ciąg dalszy klucza (bez powtórzeń)
    ['B', 'C', 'D', 'E', 'H'], # Reszta alfabetu...
    ['L', 'M', 'N', 'Q', 'S'],
    ['U', 'V', 'W', 'X', 'Z']
]

#  URUCHOMIENIE I TESTY 

print("--- ZADANIE 2.2: Zaszyfruj słowo POLITECHNIKA ---")
tekst = "POLITECHNIKA"
szyfrogram_std = szyfruj_polibiusz(tekst, tablica_standardowa)

print(f"Tekst jawny: {tekst}")
print(f"Szyfrogram (Standard): {szyfrogram_std}")
# Wynik powinien wyglądać jak ciąg par liczb, np. 35 34...


print("\nZADANIE 2.3: Funkcja odwrotna (Deszyfrowanie) ")
odszyfrowany = deszyfruj_polibiusz(szyfrogram_std, tablica_standardowa)
print(f"Odszyfrowany tekst: {odszyfrowany}")


print("\n ZADANIE 2.5: Porównanie wyników dla różnych tablic ")
# Szyfrujemy ten sam tekst drugą (własną) tablicą
szyfrogram_wlasny = szyfruj_polibiusz(tekst, tablica_wlasna)

print(f"Tekst: {tekst}")
print(f"1. Tablica Standardowa: {szyfrogram_std}")
print(f"2. Tablica Własna:      {szyfrogram_wlasny}")

# Wnioski
if szyfrogram_std != szyfrogram_wlasny:
    print("\nWNIOSEK: Zmiana układu liter w tablicy całkowicie zmienia szyfrogram.")