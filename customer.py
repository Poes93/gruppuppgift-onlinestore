"""customer.py – kundklassen Customer och undantaget InvalidCustomerDataError.

Steg 2: Customer med customer_id, name, city, orders_count, returns_count,
        total_spend + __str__ (kundnummer, namn, antal order).
Steg 3: @property med setter för name och customer_id (tomt = fel),
        inga negativa tal, inte fler returer än order,
        returandelen räknas på ETT ställe – säkert värde när orders_count är 0.
Steg 4: InvalidCustomerDataError(Exception) – alla valideringsfel kastar det.

Se instruktioner/tema-3-natbutiken.md
"""