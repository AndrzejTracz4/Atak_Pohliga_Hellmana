# Przykład uruchomienia programu na konkretnych danych

Poniżej znajduje się zapis z konsoli (log) po uruchomieniu naszego skryptu `main.py`. Program symuluje pełen scenariusz: od zaszyfrowania wiadomości, po złamanie klucza i odzyskanie tajnego tekstu.

### 1. Parametry początkowe
W naszym teście użyliśmy celowo słabej liczby pierwszej $P = 2311$. 
Dlaczego słabej? Ponieważ $P - 1 = 2310$, a liczba 2310 dzieli się wyłącznie na małe czynniki pierwsze: $2, 3, 5, 7, 11$. Tworzy to idealne warunki do przeprowadzenia ataku Pohliga-Hellmana.

### 2. Wynik działania programu

```text
Użycie ElGamala
Klucz publiczny Osoby 1 (Y): 1068
Osoba 2 wysyła szyfrogram (c1, c2): (29, 2280)
Szyfrowana wiadomość to w rzeczywistości: 1337

Atak Pohliga-Hellmana na przechwycone dane
Atakujący przechwycił Y oraz (c1, c2). Próbuje złamać klucz Y...
Udało się obliczyć klucz prywatny X: 1892

Wykorzystanie ataku do złamania kryptosystemu
Atakujący odszyfrowuje wiadomość: 1337
Kryptosystem ElGamal został przełamany.
```
### 3. Komentarz do wyników (Analiza krok po kroku)

1. **Szyfrowanie i transmisja:** Nadawca chciał przekazać tajną wiadomość o wartości `1337`. Użył klucza publicznego odbiorcy ($Y = 1068$) do wygenerowania kryptogramu. W eter poleciały dwie liczby: `(29, 2280)`. Zwykły podsłuchiwacz widzi tylko te z pozoru losowe wartości.

2. **Uruchomienie ataku:** W tym momencie wkracza nasz algorytm. Mając dostęp wyłącznie do danych publicznych ($Y = 1068$) oraz znając parametry całego systemu, program dzieli problem na czynniki pierwsze liczby `2310`. W ułamku sekundy odnajduje poprawne reszty i za pomocą Chińskiego Twierdzenia o Resztach wylicza prywatne hasło (klucz prywatny): $X = 1892$.

3. **Weryfikacja:** Nasz program podszywa się teraz pod prawowitego odbiorcę. Używając skradzionego klucza $X = 1892$, bez problemu otwiera przechwycony szyfrogram `(29, 2280)`. Na ekranie pojawia się oryginalna wiadomość `1337`. Atak zakończył się całkowitym przełamaniem kryptosystemu ElGamal.