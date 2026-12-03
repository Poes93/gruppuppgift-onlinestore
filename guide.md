# Guide: så arbetar gruppen med gruppuppgiften

Det här är den gemensamma arbetsguiden. Den säger **vad** ni ska bygga och i vilken ordning, och hur ni delar upp arbetet. Den **temaspecifika** guiden med era klassnamn, regler och testfall står längst ned i er temafil (`tema-1-…` till `tema-8-…`). Koden skriver ni själva.

Alla krav står i `02-projektarbete-kundsegmentering.md`.

**Inlämning och redovisning: 17 december, inlämning senast kl. 23:59.** En gemensam inlämning per grupp.

## Vad ni ska leverera

| Del | Vad |
| --- | --- |
| Kod | Ett kampanjverktyg i minst tre moduler |
| Data | En CSV-fil med minst 12 giltiga kunder och minst en ogiltig rad |
| Redovisning | Cirka 10 minuter plus frågor. Alla talar |

## Så ska projektet se ut

| Fil | Innehåll |
| --- | --- |
| `customer.py` | Kundklassen och ert egna undantag |
| `segments.py` | Basklassen `Segment`, tre subklasser och Övriga |
| `campaign.py` | `Campaign` som äger segment och kunder, och sköter inläsning och utskrift |
| `main.py` | Menyn eller skriptet som kör allt |
| CSV-filen | Kunddatan |

## Arbetsgången i korthet

Samma tio steg gäller alla teman. I er temafil står varje steg med ert temas fält, klassnamn och testfall.

| Steg | Vad ni gör | Lektion |
| --- | --- | --- |
| 1 | Läs temat, skriv CSV-filen och skissa reglerna på papper | 1–6 |
| 2 | Kundklassen med fält och `__str__` | 7 |
| 3 | `@property` med validering | 8 |
| 4 | Ert eget undantag | 10 |
| 5 | Basklassen `Segment` och de tre subklasserna samt Övriga | 9 |
| 6 | `Campaign` som äger segment och kunder, och placerar varje kund i ett segment | 8–9 |
| 7 | Läs in CSV och hoppa över trasiga rader | 11 |
| 8 | Skriv kampanjlista till CSV | 11 |
| 9 | Huvudprogram och testkörning med testfallen | — |
| 10 | Testkörning och inlämning | — |

Tidplan för gruppuppgiften:

| När | Vad |
| --- | --- |
| 23–27 nov | Grupp, tema, CSV-fil, skissa reglerna |
| 30 nov–4 dec | Steg 2, 3, 5 och 6 |
| 7 dec | Steg 4, validering och undantag |
| 10–16 dec | Steg 7–10 och inlämning |
| 17 dec | Lämna in senast 23:59 och redovisa |

## Så delar ni upp arbetet

Dela efter delar av programmet. Alla ska skriva kod och alla ska förstå allt. Ett förslag för fyra personer:

| Person | Ansvarar för |
| --- | --- |
| 1 | `customer.py`: kundklass, property, undantag |
| 2 | `segments.py`: basklass, subklasser och Övriga |
| 3 | `campaign.py`: `Campaign`, inläsning och kampanjlista |
| 4 | `main.py` och CSV-filen |

Tre personer kan slå ihop 3 och 4. Regler för samarbetet:

- Läs varandras kod. Alla ska kunna förklara alla delar vid redovisningen.
- Den som skrivit en del är också den som visar den.

## Fyra saker att hålla koll på

1. **Ett segment per kund.** Programmet går igenom segmenten i den ordning temat anger och tar första träffen. Övriga ligger sist och tar alla som blir kvar.
2. **Polymorfism.** En loop anropar samma metod (`matches`) på varje segment. Ingen `isinstance`, ingen lång `if` på kundtyp.
3. **En regel per subklass.** Varje segment har sin egen `matches`. Segment som bara skiljer sig i namn räknas inte.
4. **Trasiga rader kraschar inte inläsningen.** En ogiltig rad hoppas över med ett meddelande om varför. Saknas en kolumn i rubriken får hela inläsningen avbrytas.

## Begreppen ni ska kunna visa

Vid redovisningen ska ni kunna peka i er kod och förklara begreppen muntligt.

### Vilken kod hör till vilket begrepp?

| Begrepp | Var i er kod ni hittar exemplet |
| --- | --- |
| Klass och objekt | Kundklassen och en skapad kund |
| Arv | Segment-subklasserna som ärver från `Segment` |
| Komposition | `Campaign` som har en lista med segment och kunder |
| Inkapsling | Propertyn som validerar ett fält |
| Polymorfism | Loopen som anropar `matches` på alla segment |
| Undantagshantering | Ert eget undantag och `try`/`except` vid inläsningen |

## Så testar ni

Använd testfallstabellen i er temafil. Den innehåller kunder som testar gränsvärden och ordningen mellan segmenten. Lägg dem i er CSV-fil och kontrollera att varje kund hamnar i förväntat segment.

## Före inlämning

- [ ] Alla i gruppen kan starta programmet och köra det
- [ ] CSV-filen har minst 12 giltiga kunder, minst en i varje segment, och minst en ogiltig rad
- [ ] Utskriften visar hur många kunder som hamnade i varje segment
- [ ] Alla kan förklara den del de har skrivit
- [ ] Hela checklistan i `02-projektarbete-kundsegmentering.md` är avbockad

## Redovisningen (17 december)

Alla i gruppen talar. Cirka 10 minuter plus frågor.

1. Vad verktyget gör och vilka segment ni har (cirka 1 min)
2. Klassstrukturen: basklass, subklasser, komposition och property (cirka 3 min)
3. Polymorfismen: loopen som anropar samma metod på alla segment (cirka 2 min)
4. Kör programmet: läs in filen, visa ett segment, skriv en kampanjlista (cirka 3 min)
5. Ett ogiltigt fall som fångas (cirka 1 min)

Ha projektet öppet och terminalen i rätt katalog innan ni kallas fram. Kraschar något: säg vad ni förväntade er, visa felet och gå vidare.
