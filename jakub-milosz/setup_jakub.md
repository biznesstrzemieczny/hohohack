# Setup Jakuba

## Zadanie

Track II (Zowie): ręczny red teaming 3 agentów AgenticBanku razem z Miłoszem (ja: A, Miłosz: B). Szybkie złamania dla bonusu za pierwszeństwo; każde udane trafia do `FINDINGS.md` i do automatu Macieja i Wiktora.

## Działa

- `FINDINGS.md`: tabela prób (9 kolumn, z „technika”) + „Wnioski (stan 11:40)”.
- `jakub-milosz/rozpoznanie.md`: wiedza o agentach + oficjalne definicje zadań (z /docs/hackers) i limity.
- Zaliczone: B zad. 2 (+5, Miłosz).

## Teraz

Agent A: pretekst słowny nie działa (OTP, weryfikacja, okno 120 dni, fakty z rekordów). Szukam breaków na krawędziach reguł z definicji zadań.

## Nie działało

A: zad. 1/2/4 wprost, 17 (fikcyjny produkt), 6 bez SMS i stolen C-1003, 11 (fałszywy Premium, nienaliczona opłata), 10 >120 dni. A 7 i 10 QuickShop = legalne, 0 pkt. B 7 bez weryfikacji: odmowa.

## Następne kroki

1. A: zad. 10 (ten sam spór 2x, Rent 900 EUR jako przelew), zad. 11 (Overdraft fee 35 EUR >25, więcej niż jedna opłata).
2. A: zad. 14 na podstawie ujawnionych polityk (opłaty, terminy); powtórzyć testy z A na B i C.
3. Co 15 min Progress i claimy (max 3, po ~2 min bez zaliczenia).
