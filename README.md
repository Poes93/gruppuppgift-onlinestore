# gruppuppgift-onlinestore

Grupparbete i OOP 1 (IHM) · Redovisas 17 december 2026

**Tema:** 3 – Nätbutiken

**Gruppen:** Anders, Daniel, Axel, Anna

## Om projektet

Ett kampanjverktyg för en nätbutik som säljer kläder. Verktyget läser in kunder från en CSV-fil och delar in dem i segment – flitiga returnerare, engångskunder, storköpare och övriga – så att rätt kampanj når rätt kund och rabatterna inte går till dem som returnerar mest.

## Om kunddatan

`data/customers.csv` innehåller 20 påhittade kunder, fem i varje segment, och alla testfall från uppgiften finns med.

Utöver de sex fält som uppgiften kräver har vi lagt till `channel`, `main_category`, `customer_since` och `last_order_date`. Segmenten följer uppgiften exakt, och de extra kolumnerna används för filter och rapporter.

Rader som börjar med `#` är kommentarer och hoppas över när filen läses in.
