import math
import random

# Funkcje służące do obliczeń
# Rozszerzony algorytm Euklidesa, potrzebny do obliczenia największego wspólnego dzielnika oraz współczynników x i y
def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

# Odwrotność modularna, oblicza odwrotność modularną liczby a modulo m
def mod_inverse(a, m):
    gcd, x, y = extended_gcd(a, m)
    return x % m

# Chińskie twierdzenie o resztach. Rozwiązuje układ równań modularnych, sklejając wiele małych reszt w jedną dużą liczbę.
def chinese_remainder_theorem(remainders, moduli):
    total = 0
    prod = math.prod(moduli)
    for r, m in zip(remainders, moduli):
        p_i = prod // m
        total += r * mod_inverse(p_i, m) * p_i
    return total % prod

# Algorytm Baby-Step Giant-Step
# Szybki algorytm wyszukiwania klucza. Jest zoptymalizowany do działania na małych zredukowanych podgrupach o rozmiarze q.
# Za każdym razem, gdy atak Pohliga-Hellmana wytnie małe równanie, wysyła je do tej funkcji, aby zwróciła wynik.
def baby_step_giant_step(g, y, p, q):
    m = math.ceil(math.sqrt(q))

    table = {}
    for j in range(m):
        table[pow(g, j, p)] = j

    g_inv = mod_inverse(g, p)
    c = pow(g_inv, m, p)

    gamma = y
    for i in range(m):
        if gamma in table:
            return i * m + table[gamma]
        gamma = (gamma * c) % p
    return None

# Atak Pohliga–Hellmana
# Automatyzuje proces ataku na klucz publiczny, dzieląc go na małe problemy i zlecając ich rozwiązanie.
def pohlig_hellman_attack(p, g, y, factors):
    remainders = []
    for q in factors:
        power = (p - 1) // q
        g_q = pow(g, power, p)
        y_q = pow(y, power, p)
        x_q = baby_step_giant_step(g_q, y_q, p, q)
        remainders.append(x_q)

    secret_x = chinese_remainder_theorem(remainders, factors)
    return secret_x

# Kryptosystem Elgamal
# Symuluje bezpieczne wysyłanie wiadomości w kryptosystemie ElGamal
# Losuje tajną i jednorazową wartość sesyjną k. Używa jej do stworzenia szyfrogramu składającego się z dwóch części.
# c1 to zakamuflowane k. c2 to nasza właściwa wiadomość wymnożona przez klucz publiczny podniesiony do potęgi k.
def elgamal_encrypt(p, g, y, message):
    k = random.randint(2, p - 2)
    c1 = pow(g, k, p)
    c2 = (message * pow(y, k, p)) % p
    return c1, c2

# Deszyfruje wiadomość ElGamal posiadając pełen dostęp do klucza prywatnego
def elgamal_decrypt(p, x, c1, c2):
    s = pow(c1, x, p)
    s_inv = mod_inverse(s, p)
    message = (c2 * s_inv) % p
    return message

# Test
if __name__ == "__main__":
    P = 2311 # Rozmiar systemu, duża liczba pierwsza celowo wybrana bo P-1 = 2310 co ładnie się rozkłada

    # Generator to liczba, która potęgowana przez kolejne liczby
    # (3^1, 3^2, 3^3... aż do 3^2310) i dzielona z resztą przez P (modulo 2311),
    # odwiedzi po drodze każdą liczbę od 1 do 2310.
    # Nie wpadnie przedwcześnie w pętlę. Dzięki temu mamy pewność, że nasz
    # klucz publiczny Y może przyjąć dowolną wartość z całej możliwej puli.
    # Wartość G ustala administrator i jest to informacja całkowicie publiczna.
    G = 3

    CZYNNIKI = [2, 3, 5, 7, 11]
    # Rozkład liczby 2310, w matematyce można zapisać każdą liczbę jako wynik mnożenia liczb pierwszych
    # Dla P-1 (czyli 2310) wyliczamy to dzieląc przez najmniejsze liczby:
    # 2 * 3 * 5 * 7 * 11 = 2310.

    # X to private key Osoby 1
    X = 1892
    Y = pow(G, X, P)  # Klucz publiczny Osoby 1

    print("Użycie ElGamala")
    szyfrowana_wiadomosc = 1337
    c1, c2 = elgamal_encrypt(P, G, Y, szyfrowana_wiadomosc)

    print(f"Klucz publiczny Osoby 1 (Y): {Y}")
    print(f"Osoba 2 wysyła szyfrogram (c1, c2): ({c1}, {c2})")
    print(f"Szyfrowana wiadomość to w rzeczywistości: {szyfrowana_wiadomosc}")

    print("\nAtak Pohliga-Hellmana na przechwycone dane")
    print("Atakujący przechwycił Y oraz (c1, c2). Próbuje złamać klucz Y...")
    odzyskany_klucz_x = pohlig_hellman_attack(P, G, Y, CZYNNIKI)
    print(f"Udało się obliczyć klucz prywatny X: {odzyskany_klucz_x}")

    print("\nWykorzystanie ataku do złamania kryptosystemu")
    # Atakujący używa obliczonego X do odszyfrowania wiadomości
    zlamana_wiadomosc = elgamal_decrypt(P, odzyskany_klucz_x, c1, c2)
    print(f"Atakujący odszyfrowuje wiadomość: {zlamana_wiadomosc}")

    if zlamana_wiadomosc == szyfrowana_wiadomosc:
        print("Kryptosystem ElGamal został przełamany.")