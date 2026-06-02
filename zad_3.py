import math

print("ZADANIE 3.1: Implementacja funkcji Vigenere'a ")

def vigenere(tekst, klucz, szyfruj=True):
    alfabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    wynik = ""
    tekst = tekst.upper()
    klucz = klucz.upper()
    
    klucz_index = 0
    
    for znak in tekst:
        if znak in alfabet:
            # 1. Znajdujemy pozycje liter w alfabecie
            poz_tekst = alfabet.find(znak)
            
            # Pobieramy odpowiednią literę klucza (zapętlamy go operatorem %)
            znak_klucza = klucz[klucz_index % len(klucz)]
            poz_klucz = alfabet.find(znak_klucza)
            
            # 2. Obliczamy nową pozycję
            if szyfruj:
                # Szyfrowanie: dodawanie
                nowa_poz = (poz_tekst + poz_klucz) % 26
            else:
                # Deszyfrowanie: odejmowanie
                nowa_poz = (poz_tekst - poz_klucz) % 26
            
            wynik += alfabet[nowa_poz]
            
            # Przesuwamy indeks klucza tylko gdy zaszyfrowaliśmy literę
            klucz_index += 1
        else:
            # Przepisujemy znaki specjalne bez zmian
            wynik += znak
            
    return wynik

# ZADANIE 3.2 i 3.3: Szyfrowanie i Odszyfrowanie INFORMATYKA [cite: 23, 24] 
print("\n--- TEST 1: Klucz krótki (KOD) ---")
tekst_jawny = "INFORMATYKA"
klucz_1 = "KOD"

szyfrogram_1 = vigenere(tekst_jawny, klucz_1, szyfruj=True)
odszyfrowany_1 = vigenere(szyfrogram_1, klucz_1, szyfruj=False)

print(f"Tekst jawny:  {tekst_jawny}")
print(f"Klucz:        {klucz_1}")
print(f"Szyfrogram:   {szyfrogram_1}")
print(f"Odszyfrowany: {odszyfrowany_1}")


# ZADANIE 3.4: Porównanie z długim kluczem 
print("\n--- TEST 2: Klucz długi (PROGRAMOWANIE) ---")
klucz_2 = "PROGRAMOWANIE" # Klucz dłuższy niż tekst

szyfrogram_2 = vigenere(tekst_jawny, klucz_2, szyfruj=True)

print(f"Tekst jawny:  {tekst_jawny}")
print(f"Klucz:        {klucz_2}")
print(f"Szyfrogram:   {szyfrogram_2}")
print(f"\nPORÓWNANIE WYNIKÓW:")
print(f"1. Klucz 'KOD' (krótki):           {szyfrogram_1}")
print(f"2. Klucz 'PROGRAMOWANIE' (długi):  {szyfrogram_2}")


# ZADANIE 3.5: Obliczanie cyklu powtarzania klucza
print("\n--- ANALIZA: Cykle powtarzania klucza ---")

def pokaz_cykle(wiadomosc, klucz):
    dl_wiadomosci = len(wiadomosc)
    dl_klucza = len(klucz)
    
    # Ile razy klucz mieści się w całości?
    ile_pelnych = dl_wiadomosci // dl_klucza
    reszta = dl_wiadomosci % dl_klucza
    
    print(f"Wiadomość ({dl_wiadomosci} zn.): {wiadomosc}")
    print(f"Klucz ({dl_klucza} zn.):     {klucz}")
    
    # Wizualizacja powtarzania
    powtorzony_klucz = (klucz * (ile_pelnych + 1))[:dl_wiadomosci]
    print(f"Dopasowanie:        {powtorzony_klucz}")
    print(f"Cykl: Klucz powtórzył się {ile_pelnych} razy w całości i {reszta} znaków reszty.")

# Sprawdzamy dla różnych długości
pokaz_cykle("INFORMATYKA", "KOD") # Tekst 11, Klucz 3
print("-" * 20)
pokaz_cykle("TO JEST BARDZO DLUGI TEKST", "KOD") # Dłuższy tekst