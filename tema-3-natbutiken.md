# Tema 3: Nätbutiken

Det här är gruppens **examinerande gruppuppgift**. Er grupp genomför endast detta tema. Gemensamma bedömningskrav samt information om redovisning och inlämning finns i informationsbladet för gruppuppgiften. Här står de krav som gäller specifikt för ert tema.

## Uppdraget

En nätbutik som säljer kläder har ett returproblem. Butiken vill skilja flitiga returnerare från engångskunder och storköpare, så att rabatter inte går till dem som returnerar mest.

Ni bygger kampanjverktyget som läser in kundfilen, delar in kunderna i segment och tar fram en lista per kampanj.

## Kunddatan

Kundklassen ska ha de här fälten:

| Fält | Typ | Betydelse |
| --- | --- | --- |
| `customer_id` | `str` | Unikt kundnummer |
| `name` | `str` | Kundens namn |
| `city` | `str` | Leveransstad |
| `orders_count` | `int` | Antal lagda order |
| `returns_count` | `int` | Antal order som kunden returnerat |
| `total_spend` | `float` | Summa köp i kronor, efter returer |

Så här kan filen börja:

```csv
customer_id,name,city,orders_count,returns_count,total_spend
N001,Maja Öberg,Stockholm,12,1,8450.00
N002,Ali Karimi,Uppsala,6,5,3120.50
N003,Lena Forsberg,Västerås,1,0,399.00
```

Testdatan skriver ni själva: minst 12 giltiga kunder, minst en i varje segment, och minst en ogiltig rad.

## Segment och ordning

Bygg **exakt de här tre** kampanjsegmenten, plus Övriga sist. Programmet tar första träffen. Gränserna är inklusive.

Räkna returandelen bara när `orders_count` är större än noll: `returns_count / orders_count`. En kund med noll order har ingen andel och ska inte krascha programmet. Den kunden hamnar i Övriga.

| Ordning | Segment | Klassnamn | Regel | Kampanj |
| --- | --- | --- | --- | --- |
| 1 | Flitig returnerare | `FrequentReturner` | minst 2 order och returandel på minst `0.5` | Storleksguide i stället för rabatt |
| 2 | Engångskund | `OneTimeBuyer` | `orders_count == 1` | Rabatt på det andra köpet |
| 3 | Storköpare | `BigSpender` | `total_spend >= 5000` | Förtur till rean |
| 4 | Övriga | `OtherCustomer` | Alla som blir kvar | Ingen kampanj just nu |

## Kampanjlistan

Butiken vill börja med utskicket till de flitiga returnerarna. Listan som skrivs till fil ska ha en rad per kund, med minst kundnummer, namn, antal order och antal returer. Verktyget ska kunna skriva en lista för vilket segment som helst.

## Ogiltig data att fånga

- Tomt namn eller tomt kundnummer
- Fler returer än order
- Negativt antal eller belopp, eller ett värde som inte går att tolka som ett tal

## Vid redovisningen

Var beredda att förklara hur ni undviker division med noll när en kund har noll order, och var den kontrollen sitter.

## Guide: bygg det steg för steg

Följ stegen i ordning och kör programmet efter varje steg. Här står *vad* som ska göras och *vad som ska finnas*. Koden skriver ni själva. Den gemensamma arbetsguiden med filstruktur och arbetsfördelning finns i `guide.md`.

### Steg 1: Förbered innan ni skriver klasser (lektion 1–6)

1. Skapa en projektmapp med `customer.py`, `segments.py`, `campaign.py`, `main.py` och en CSV-fil, till exempel `customers.csv`.
2. Skriv CSV-filen med rubrikraden ovan. Använd testfallen längst ner som underlag. Ni behöver minst 12 giltiga kunder och minst en ogiltig rad.
3. Rita på papper vilken ordning segmenten testas i och vilka fält varje regel läser: `orders_count` och `returns_count` för Flitig returnerare, bara `orders_count` för Engångskund, `total_spend` för Storköpare.

### Steg 2: Kundklassen i `customer.py` (lektion 7)

- Skapa klassen `Customer` med de sex fälten i tabellen.
- Skriv en `__init__` som tar emot alla sex.
- Skriv en `__str__` som visar kundnummer, namn och antal order.
- Skapa tre kunder i `main.py` och skriv ut dem.

### Steg 3: Validering med property (lektion 8)

- Gör `name` och `customer_id` till `@property` med `setter`. Tomt värde ska ge ett fel.
- Validera att `orders_count`, `returns_count` och `total_spend` inte är negativa.
- Validera att returerna inte är fler än order. Den kontrollen jämför två fält. Gör den när båda är satta, till exempel sist i `__init__`.
- Räkna returandelen på **ett enda ställe**, till exempel en property eller metod på kundklassen. Är `orders_count` noll ska den ge ett säkert värde i stället för att dividera med noll. Segmentet läser sedan den här egenskapen.

### Steg 4: Ert eget undantag (lektion 10)

- Skapa `InvalidCustomerDataError` som ärver från `Exception`.
- Låt alla valideringsfel kasta det, med en text som säger vilket fält och vad som var fel.
- CSV ger bara text. Tänk på att `int()` och `float()` kan ge `ValueError` om texten inte är ett tal. Gör om det till ert undantag eller fånga båda vid inläsningen.

### Steg 5: Segmenten i `segments.py` (lektion 9)

- Skapa basklassen `Segment` med namn, beskrivning och en `matches(customer)` som subklasserna överskuggar.
- Skapa subklasserna i den här ordningen, var och en med sin egen regel:
  1. `FrequentReturner`: minst 2 order och returandel på minst 0,5
  2. `OneTimeBuyer`: exakt 1 order
  3. `BigSpender`: köp för minst 5000 kronor
  4. `OtherCustomer`: returnerar alltid `True`
### Steg 6: `Campaign` i `campaign.py` (lektion 8–9)

- `Campaign` äger en lista med segmenten (i rätt ordning, Övriga sist) och en lista med kunder.
- En metod tar en kund och går igenom segmenten i ordning. Första segmentet som säger `True` från `matches` vinner. Ingen `isinstance`.
- Lägg till metoder som: placerar alla kunder, listar kunderna i ett valt segment och räknar hur många som hamnat i varje segment.

### Steg 7: Läs in CSV (lektion 11)

- Använd `try`/`except` runt filläsningen. En fil som saknas ska ge ett tydligt fel.
- Kontrollera rubrikraden. Saknas en kolumn avbryter ni hela inläsningen.
- Skapa en kund per rad. Ger raden ett fel: skriv radnummer och orsak, hoppa över raden och fortsätt med nästa.

### Steg 8: Skriv kampanjlistan

- Användaren väljer ett segment. Skriv en CSV med rubrikrad och en rad per kund: `customer_id`, `name`, `orders_count`, `returns_count`.
- Använd `try`/`except` runt skrivningen.
- Testa med flera olika segment, inte bara “Flitig returnerare”.

### Steg 9: Huvudprogram och test

- Bygg en meny eller ett skript med: läs in fil, visa antal per segment, lista ett segment, skriv kampanjlista.
- Kör programmet med testfallen nedan och kontrollera att varje kund hamnar rätt.

| Order | Returer | Köp (kr) | Förväntat segment | Vad det testar |
| --- | --- | --- | --- | --- |
| 6 | 5 | 3120.50 | `FrequentReturner` | Hög returandel |
| 2 | 1 | 900 | `FrequentReturner` | Returandelen 0,5 ingår |
| 10 | 4 | 6000 | `BigSpender` | Returandel 0,4 räcker inte, men köpen gör det |
| 1 | 1 | 6000 | `OneTimeBuyer` | Kräver minst 2 order för returnerare, och engångskund går före storköpare |
| 1 | 0 | 399 | `OneTimeBuyer` | Vanlig engångskund |
| 0 | 0 | 0 | `OtherCustomer` | Noll order får inte krascha |
| 3 | 1 | 900 | `OtherCustomer` | Inget segment passar |
| 2 | 3 | 500 | *ogiltig rad* | Fler returer än order |

### Steg 10: Inlämning

- Var beredda att förklara frågan under “Vid redovisningen”.
- Gå igenom checklistan i gruppuppgiften innan ni lämnar in koden.
