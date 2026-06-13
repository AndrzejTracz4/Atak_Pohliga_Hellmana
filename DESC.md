# Opis Projektu: Atak Pohliga-Hellmana na kryptosystem ElGamal

## 1. Postawienie problemu

Wyobraź sobie, że szyfrowanie danych to zamykanie ich w sejfie z bardzo skomplikowanym zamkiem szyfrowym. W kryptosystemie ElGamal bezpieczeństwo tego zamka opiera się na tzw. problemie logarytmu dyskretnego. W uproszczeniu, matematycznie wygląda to tak:
$$g^x \equiv y \pmod p$$

Znamy liczbę startową ($g$), wynik końcowy ($y$) i rozmiar naszego matematycznego zegara, na którym liczymy ($p$). Problem polega na tym, że nie znamy $x$, czyli naszego tajnego hasła. Zgadnięcie go w normalnych warunkach jest praktycznie niemożliwe, bo kombinacji są miliardy.

Nasz projekt pokazuje jednak, że ten system ma lukę. Jeśli programista źle dobierze wielkość zegara, czyli liczbę $p$, a dokładnie: jeśli rozmiar $p-1$ da się podzielić na bardzo małe kawałki (w matematyce to "liczba gładka"), to sejf staje się bezużyteczny. Atak Pohliga-Hellmana pozwala błyskawicznie wykorzystać ten błąd i wyciągnąć hasło.

## 2. Opis rozwiązania

Szukanie klucza tradycyjną metodą brute-force to sprawdzanie każdej z miliardów możliwości po kolei, co zajęłoby lata. Nasz algorytm omija ten problem, wykorzystując matematyczną lukę: rozmiar przestrzeni kluczy ($p-1$) składa się z kilku małych liczb (np. 2, 3, 5, 7, 11).

Zamiast zgadywać całość, rozbijamy problem na trzy konkretne etapy:

1. **Redukcja równania (Atak Pohliga-Hellmana):** Zamiast szukać pełnego klucza w ogromnym zbiorze, używamy potęgowania, żeby "skrócić" równanie. Odcinamy niepotrzebne dane i zmniejszamy problem do małych, wyizolowanych pytań. Zamiast pytać "Jaki jest pełny klucz?", program pyta: "Jaką resztę z dzielenia daje ten klucz, jeśli podzielimy go przez 5?". 
2. **Obliczanie reszt (Baby-Step Giant-Step):** Kiedy zredukowaliśmy zadanie do tak małego rozmiaru (przy dzieleniu przez 5 wynikiem może być tylko 0, 1, 2, 3 lub 4), odgadnięcie tej reszty zajmuje procesorowi ułamek sekundy. Obliczamy w ten sposób cząstkowe reszty po kolei dla wszystkich małych dzielników (2, 3, 5, 7 itd.).
3. **Złożenie wyniku (Chińskie Twierdzenie o Resztach):** Kiedy mamy już zebrany komplet informacji (np. algorytm wyliczył, że tajny klucz daje resztę 1 z dzielenia przez 2, resztę 4 z dzielenia przez 5, itd.), wprowadzamy je do funkcji Chińskiego Twierdzenia o Resztach. Działa ona jak algebraiczny kompilator, bierze te wszystkie cząstkowe reszty i na ich podstawie bezbłędnie wylicza jedną, ostateczną wartość: nasz oryginalny klucz prywatny.

## 3. Szczegóły teoretyczne

Żeby ten prosty pomysł zadziałał w kodzie, musieliśmy użyć konkretnych wzorów. 

Rozmiar naszego sejfu ($p-1$) możemy zapisać jako mnożenie mniejszych liczb pierwszych (nazwijmy je $q$):
$$p-1 = q_1 \cdot q_2 \cdot \dots \cdot q_k$$

Żeby odizolować tylko jedną, małą zagadkę (np. dla czynnika $q_i$), bierzemy nasze równanie i podnosimy obie jego strony do specjalnej potęgi: $\frac{p-1}{q_i}$. Wygląda to tak:
$$(g^x)^{\frac{p-1}{q_i}} \equiv y^{\frac{p-1}{q_i}} \pmod p$$

Dzięki prawom matematyki a konkretnie to Małemu Twierdzeniu Fermata, wszystkie wielkie i niepotrzebne liczby po prostu znikają, zamieniają się w jedynkę. Zostaje nam miniaturowe równanie do rozwiązania. Wiemy z niego, że nasza część hasła ($x_i$) kryje się tutaj:
$$(g^{\frac{p-1}{q_i}})^{x_i} \equiv y^{\frac{p-1}{q_i}} \pmod p$$

Rozwiązujemy takie małe równanie dla każdego czynnika po kolei, używając algorytmu Baby-Step Giant-Step. Otrzymujemy zestaw małych reszt:
$$x \equiv x_1 \pmod{q_1}$$
$$x \equiv x_2 \pmod{q_2}$$
$$x \equiv \dots$$

Na koniec odpalamy Chińskie Twierdzenie o Resztach, które sumuje te wyniki przez tzw. odwrotności modularne wyliczane Rozszerzonym Algorytmem Euklidesa i podaje nam dokładną wartość $x$.
