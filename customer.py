# customer.py
# Gör om en CSV-rad till en kontrollerad kund som resten av programmet kan använda.
# All text från CSV:n görs om till rätt typ (heltal, decimaltal) och kontrolleras
# mot reglerna i uppgiften. Ogiltig data stoppas med vårt eget undantag.


# 1. Eget undantag
# Ärver från Exception så att det kan användas med raise och fångas med except.
# Uppgiften kräver minst en egen undantagsklass.
class InvalidCustomerDataError(Exception):
    """Kastas när kunddata inte kan konverteras till en Customer."""


# 2. Klassen Customer
# Mallen för en kund. Varje rad i CSV:n blir ett Customer-objekt.
class Customer:
    def __init__(self, customer_id, name, city, orders_count, returns_count, total_spend,
                 channel, main_category, customer_since, last_order_date):
        # Parametrarna står i samma ordning som kolumnerna i CSV:n.
        # self.x = x går via vakterna (@property) nedan, så allt kontrolleras direkt.
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.orders_count = orders_count
        self.returns_count = returns_count
        self.total_spend = total_spend

        # De fyra extra kolumnerna sparas som de är, utan regler.
        self.channel = channel
        self.main_category = main_category
        self.customer_since = customer_since
        self.last_order_date = last_order_date

        # Regel som jämför två fält: en kund kan inte returnera fler varor än den köpt.
        # Ligger i konstruktorn eftersom båda värdena måste vara satta först.
        if self.returns_count > self.orders_count:
            raise InvalidCustomerDataError("Antal returer får inte vara fler än antal order.")

    # --- Vakter (@property) ---
    # Getter: lämnar tillbaka det sparade värdet när någon läser t.ex. kund.name.
    # Setter: körs när värdet sätts och kontrollerar det innan det sparas i _namn.

    # Namn: får inte vara tomt (mellanslag räknas som tomt tack vare strip).
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        text = value.strip() if isinstance(value, str) else ""
        if not text:
            raise InvalidCustomerDataError("Namnet får inte vara tomt.")
        self._name = text

    # Kund-id: får inte vara tomt.
    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        text = value.strip() if isinstance(value, str) else ""
        if not text:
            raise InvalidCustomerDataError("Kund-id får inte vara tomt.")
        self._customer_id = text

    # Antal order: görs om från text till heltal, får inte vara negativt.
    @property
    def orders_count(self):
        return self._orders_count

    @orders_count.setter
    def orders_count(self, value):
        try:
            number = int(value)
        except ValueError:
            # Pythons ValueError blir vårt eget undantag med ett tydligt meddelande.
            raise InvalidCustomerDataError(f"Antal order måste vara ett heltal: {value!r}")
        if number < 0:
            raise InvalidCustomerDataError("Antal order får inte vara negativt.")
        self._orders_count = number

    # Antal returer: samma regler som antal order.
    @property
    def returns_count(self):
        return self._returns_count

    @returns_count.setter
    def returns_count(self, value):
        try:
            number = int(value)
        except ValueError:
            raise InvalidCustomerDataError(f"Antal returer måste vara ett heltal: {value!r}")
        if number < 0:
            raise InvalidCustomerDataError("Antal returer får inte vara negativt.")
        self._returns_count = number

    # Totalt köp: görs om till decimaltal (float) eftersom belopp har ören.
    @property
    def total_spend(self):
        return self._total_spend

    @total_spend.setter
    def total_spend(self, value):
        try:
            number = float(value)
        except ValueError:
            raise InvalidCustomerDataError(f"Totalt köp måste vara ett tal: {value!r}")
        if number < 0:
            raise InvalidCustomerDataError("Totalt köp får inte vara negativt.")
        self._total_spend = number

    # Returandel: räknas på ett enda ställe. Används av segmenten (customer.return_rate).
    # Bara getter, ingen setter, så den kan läsas men aldrig ändras utifrån.
    # 0 order ger 0.0 i stället för att dela med noll och krascha.
    @property
    def return_rate(self):
        if self.orders_count == 0:
            return 0.0
        return self.returns_count / self.orders_count

    # Hur kunden ser ut med print(kund).
    def __str__(self):
        return f"{self.customer_id}: {self.name} ({self.city}) – {self.orders_count} order, {self.returns_count} returer"


# 3. Test
# Körs bara när filen startas direkt, inte när den importeras av campaign.py.
if __name__ == "__main__":
    # En giltig kund från customers.csv. Värdena skickas som text, precis som från filen.
    sara = Customer("N005", "Sara Lindqvist", "Malmö", "10", "4", "6000.00",
                    "direct", "skor", "2024-04-18", "2026-11-20")
    print(sara.name)
    print(sara.city)
    print(sara.orders_count)
    print(sara.orders_count + 1)    # Bevisar att "10" blivit ett riktigt tal.
    print(sara.total_spend + 100)   # Bevisar att "6000.00" blivit ett riktigt tal.
    print(sara.return_rate)
    print(sara)

    # Ogiltiga kunder: en per regel i uppgiften. Varje fel fångas och skrivs ut.
    try:
        # Fler returer än order.
        Customer("N021", "Ogiltig Kund", "Stockholm", "2", "3", "500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)

    try:
        # Tomt namn.
        Customer("N022", "", "Stockholm", "2", "1", "500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)

    try:
        # Text i stället för ett tal.
        Customer("N023", "Ogiltig Kund", "Stockholm", "abc", "1", "500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)

    try:
        # Negativt belopp.
        Customer("N024", "Ogiltig Kund", "Stockholm", "2", "1", "-500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)