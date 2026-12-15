# segments.py
# Delar in kunderna i kampanjsegment enligt reglerna i temat.
# Basklassen Segment innehåller det som alla segment har gemensamt: namn, beskrivning och kampanjtext.
# Varje subklass har en egen matches() som svarar True eller False för en kund.
# Campaign prövar segmenten i ordning, och första träff gäller. Övriga ligger sist och tar resten.

class Segment:
    """Basklass för alla segment: namn, beskrivning och kampanjtext.
    Varje subklass ärver detta och har en egen matches()."""

    def __init__(self, name, description, campaign_text):
        self.name = name                    # t.ex. "Engångskund"
        self.description = description      # regeln, t.ex. "exakt 1 order"
        self.campaign_text = campaign_text  # kampanjen, t.ex. "Rabatt på andra köpet"

    def matches(self, customer):
        """Ingen egen regel här. Varje subklass svarar True eller False."""
        return False

    def __str__(self):
        """Det som visas med print(segment)."""
        return f"{self.name} - {self.description}"


class FrequentReturner(Segment):
    """Minst 2 order och returandel minst 0.5."""

    def __init__(self, name, description, campaign_text):
        # Skickar vidare till basklassen, som sparar värdena.
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
        # return_rate räknas ut i Customer. >= eftersom gränsen är inklusive.
        if customer.orders_count >= 2 and customer.return_rate >= 0.5:
            return True
        else:
            return False


class OneTimeBuyer(Segment):
    """Exakt 1 order."""

    def __init__(self, name, description, campaign_text):
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
        if customer.orders_count == 1:
            return True
        else:
            return False


class BigSpender(Segment):
    """Har köpt för minst 5000 kr."""

    def __init__(self, name, description, campaign_text):
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
        if customer.total_spend >= 5000:
            return True
        else:
            return False


class OtherCustomer(Segment):
    """Alla som blir kvar. Måste ligga sist i listan."""

    def __init__(self, name, description, campaign_text):
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
        # Alla kunder passar här.
        return True


# Körs bara med "python segments.py", inte när campaign.py importerar filen.
if __name__ == "__main__":
    segments = [
        FrequentReturner("Flitig returnerare", "minst 2 order och returandel minst 0,5", "Storleksguide, ingen rabatt"),
        OneTimeBuyer("Engångskund", "exakt 1 order", "Rabatt på andra köpet"),
        BigSpender("Storköpare", "köp för minst 5000 kr", "Förtur till rean"),
        OtherCustomer("Övriga", "alla som blir kvar", "Ingen kampanj"),
    ]
    for segment in segments:
        print(segment)