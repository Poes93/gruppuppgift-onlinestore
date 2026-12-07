# segments.py
# Här finns alla segment för tema 3, Nätbutiken.
# Ett segment är en grupp kunder som får samma kampanj.


# ---------------------------------------------------------------
# BASKLASSEN
# Alla segment ärver från den här klassen.
# Här finns det som ALLA segment har gemensamt.
# ---------------------------------------------------------------
class Segment:

    def __init__(self, name, description):
        # Varje segment har ett namn och en beskrivning (kampanjen).
        self.name = name
        self.description = description

    def matches(self, customer):
        # Den här metoden ska avgöra om kunden hör till segmentet.
        # Basklassen vet inte själv vilken regel som gäller,
        # så varje subklass MÅSTE skriva en egen matches().
        # Glömmer man det kastas ett fel som påminner om det.
        raise NotImplementedError("Varje segment måste ha en egen matches()")

    def return_rate(self, customer):
        # DELAD BERÄKNING: returandel = antal returer / antal order.
        # Den ligger här i basklassen, så den bara finns på ett ställe.

        # Om kunden har 0 order kan vi inte dela med 0 (det kraschar).
        # Då finns ingen returandel, och vi returnerar None.
        if customer.orders_count == 0:
            return None

        return customer.returns_count / customer.orders_count

    def __str__(self):
        # Bestämmer vad som skrivs ut när man gör print(segment).
        return self.name + ": " + self.description


# ---------------------------------------------------------------
# SUBKLASS 1: Flitig returnerare
# Regel: minst 2 order OCH returandel minst 0.5
# ---------------------------------------------------------------
class FrequentReturner(Segment):

    def __init__(self):
        # super() anropar basklassens __init__, som sparar namn och beskrivning.
        super().__init__("Flitig returnerare", "Storleksguide, ingen rabatt")

    def matches(self, customer):
        # Först kollar vi antal order.
        # Har kunden färre än 2 order hör den inte hit.
        if customer.orders_count < 2:
            return False

        # Nu vet vi att kunden har minst 2 order,
        # så returandelen kan räknas ut utan att dela med 0.
        rate = self.return_rate(customer)

        # >= betyder "större än eller lika med" (gränsen är inklusive).
        if rate >= 0.5:
            return True
        else:
            return False


# ---------------------------------------------------------------
# SUBKLASS 2: Engångskund
# Regel: exakt 1 order
# ---------------------------------------------------------------
class OneTimeBuyer(Segment):

    def __init__(self):
        super().__init__("Engångskund", "Rabatt på andra köpet")

    def matches(self, customer):
        if customer.orders_count == 1:
            return True
        else:
            return False


# ---------------------------------------------------------------
# SUBKLASS 3: Storköpare
# Regel: har köpt för minst 5000 kr
# ---------------------------------------------------------------
class BigSpender(Segment):

    def __init__(self):
        super().__init__("Storköpare", "Förtur till rean")

    def matches(self, customer):
        if customer.total_spend >= 5000:
            return True
        else:
            return False


# ---------------------------------------------------------------
# SUBKLASS 4: Övriga
# Regel: tar ALLA kunder som inte passade i något annat segment.
# Därför måste den alltid ligga sist i listan.
# ---------------------------------------------------------------
class OtherCustomer(Segment):

    def __init__(self):
        super().__init__("Övriga", "Ingen kampanj")

    def matches(self, customer):
        # Alla kunder passar här, så vi returnerar alltid True.
        return True


# ---------------------------------------------------------------
# LISTA MED SEGMENTEN I RÄTT ORDNING
# campaign.py använder den här funktionen.
# Segmenten prövas uppifrån och ner, och första träff gäller.
# ---------------------------------------------------------------
def create_segments():
    segments = [
        FrequentReturner(),  # prövas först
        OneTimeBuyer(),
        BigSpender(),
        OtherCustomer(),     # prövas sist, tar resten
    ]
    return segments


# ---------------------------------------------------------------
# TEST
# Den här delen körs bara när man startar filen direkt:
#     python segments.py
# Den körs INTE när campaign.py importerar filen.
# ---------------------------------------------------------------
if __name__ == "__main__":

    # En enkel påhittad kund som bara används för att testa.
    # Så kan vi testa segmenten innan customer.py är klar.
    class TestCustomer:
        def __init__(self, customer_id, orders_count, returns_count, total_spend):
            self.customer_id = customer_id
            self.orders_count = orders_count
            self.returns_count = returns_count
            self.total_spend = total_spend

    # Kunder med samma värden som i customers.csv.
    # Bredvid står vilket segment de borde hamna i.
    test_customers = [
        TestCustomer("N004", 2, 1, 900.0),   # Flitig returnerare (exakt 0.5)
        TestCustomer("N010", 8, 4, 5200.0),  # Flitig returnerare (prövas före Storköpare)
        TestCustomer("N006", 1, 1, 6000.0),  # Engångskund (prövas före Storköpare)
        TestCustomer("N014", 5, 0, 5000.0),  # Storköpare (exakt 5000)
        TestCustomer("N007", 0, 0, 0.0),     # Övriga (0 order, ingen krasch)
        TestCustomer("N020", 5, 2, 2400.0),  # Övriga
    ]

    segments = create_segments()

    # Skriv ut alla segment (använder __str__).
    print("Segmenten:")
    for segment in segments:
        print("  ", segment)

    # Pröva varje kund mot segmenten i ordning.
    print()
    print("Test:")
    for customer in test_customers:
        for segment in segments:
            if segment.matches(customer):
                print("  ", customer.customer_id, "->", segment.name)
                break  # första träff gäller, sluta leta