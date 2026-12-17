

class InvalidCustomerDataError(Exception):
    """Kastas när kunddata inte kan konverteras till en Customer."""


class Customer:
    def __init__(self, customer_id, name, city, orders_count, returns_count, total_spend,
                 channel, main_category, customer_since, last_order_date):
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.orders_count = orders_count
        self.returns_count = returns_count
        self.total_spend = total_spend

        self.channel = channel
        self.main_category = main_category
        self.customer_since = customer_since
        self.last_order_date = last_order_date

        if self.returns_count > self.orders_count:
            # ========== RAISE 1 AV 9: FLER RETURER ÄN ORDER ==========
            raise InvalidCustomerDataError("Antal returer får inte vara fler än antal order.")


    # ========== PUNKT 2: PROPERTY - vakten för name ==========
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        text = value.strip() if isinstance(value, str) else ""
        if not text:
            # ========== RAISE 2 AV 9: TOMT NAMN ==========
            raise InvalidCustomerDataError("Namnet får inte vara tomt.")
        self._name = text

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        text = value.strip() if isinstance(value, str) else ""
        if not text:
            # ========== RAISE 3 AV 9: TOMT KUND-ID ==========
            raise InvalidCustomerDataError("Kund-id får inte vara tomt.")
        self._customer_id = text

    @property
    def orders_count(self):
        return self._orders_count

    @orders_count.setter
    def orders_count(self, value):
        try:
            number = int(value)
        except ValueError:
            # ========== RAISE 4 AV 9: ANTAL ORDER ÄR INTE ETT HELTAL ==========
            raise InvalidCustomerDataError(f"Antal order måste vara ett heltal: {value!r}")
        if number < 0:
            # ========== RAISE 5 AV 9: ANTAL ORDER ÄR NEGATIVT ==========
            raise InvalidCustomerDataError("Antal order får inte vara negativt.")
        self._orders_count = number

    @property
    def returns_count(self):
        return self._returns_count

    @returns_count.setter
    def returns_count(self, value):
        try:
            number = int(value)
        except ValueError:
            # ========== RAISE 6 AV 9: ANTAL RETURER ÄR INTE ETT HELTAL ==========
            raise InvalidCustomerDataError(f"Antal returer måste vara ett heltal: {value!r}")
        if number < 0:
            # ========== RAISE 7 AV 9: ANTAL RETURER ÄR NEGATIVT ==========
            raise InvalidCustomerDataError("Antal returer får inte vara negativt.")
        self._returns_count = number

    @property
    def total_spend(self):
        return self._total_spend

    @total_spend.setter
    def total_spend(self, value):
        try:
            number = float(value)
        except ValueError:
            # ========== RAISE 8 AV 9: TOTALT KÖP ÄR INTE ETT TAL ==========
            raise InvalidCustomerDataError(f"Totalt köp måste vara ett tal: {value!r}")
        if number < 0:
            # ========== RAISE 9 AV 9: TOTALT KÖP ÄR NEGATIVT ==========
            raise InvalidCustomerDataError("Totalt köp får inte vara negativt.")
        self._total_spend = number

    @property
    def return_rate(self):
        if self.orders_count == 0:
            return 0.0
        return self.returns_count / self.orders_count

    def __str__(self):
        return f"{self.customer_id}: {self.name} ({self.city}) – {self.orders_count} order, {self.returns_count} returer"


if __name__ == "__main__":
    sara = Customer("N005", "Sara Lindqvist", "Malmö", "10", "4", "6000.00",
                    "direct", "skor", "2024-04-18", "2026-11-20")
    print(sara.name)
    print(sara.city)
    print(sara.orders_count)
    print(sara.orders_count + 1)
    print(sara.total_spend + 100)
    print(sara.return_rate)
    print(sara)

    try:
        Customer("N021", "Ogiltig Kund", "Stockholm", "2", "3", "500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)

    try:
        Customer("N022", "", "Stockholm", "2", "1", "500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)

    try:
        Customer("N023", "Ogiltig Kund", "Stockholm", "abc", "1", "500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)

    try:
        Customer("N024", "Ogiltig Kund", "Stockholm", "2", "1", "-500",
                 "organic", "tröjor", "2026-01-01", "2026-02-01")
    except InvalidCustomerDataError as error:
        print(error)