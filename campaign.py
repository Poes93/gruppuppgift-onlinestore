import csv
from customer import InvalidCustomerDataError, Customer
from segments import FrequentReturner, OneTimeBuyer, BigSpender, OtherCustomer

COLUMNS = [
    "customer_id", "name", "city", "orders_count", "returns_count", "total_spend",
    "channel", "main_category", "customer_since", "last_order_date",
]

class Campaign:
    def __init__(self):
        # ========== KOMPOSITION: Campaign håller ihop allt. Den har alla segment och alla kunder.
        self.segments = [
            FrequentReturner("Flitig returnerare", "minst 2 order och returandel minst 0,5", "Storleksguide, ingen rabatt"),
            OneTimeBuyer("Engångskund", "exakt 1 order", "Rabatt på andra köpet"),
            BigSpender("Storköpare", "köp för minst 5000 kr", "Förtur till rean"),
            OtherCustomer("Övriga", "alla som blir kvar", "Ingen kampanj"),
        ]

        self.customers = []

    def segment_for(self, customer):
        """Returnerar första segmentet som matchar kunden."""
        # ========== POLYMORFISM: Alla segment får samma fråga och svarar på sitt eget sätt. Första som säger ja får kunden, därför ligger Övriga sist.
        for segment in self.segments:
            if segment.matches(customer):
                return segment
        return None

    def place_all(self):
        """Returnerar en dict: segmentnamn- lista med kunder i segmentet."""
        placed = {}

        for segment in self.segments:
            placed[segment.name] = []

        for customer in self.customers:
            segment = self.segment_for(customer)
            if segment is not None:
                placed[segment.name].append(customer)

        return placed

    def customers_in(self, segment_name):
        """Returnerar kunderna i ett segment."""
        placed = self.place_all()
        return placed[segment_name]

    def count_per_segment(self):
        """Returnerar en dict: segmentnamn- antal kunder."""
        placed = self.place_all()
        counts = {}
        for name in placed:
            counts[name] = len(placed[name])
        return counts

    def load_csv(self, filename):
        """Läser in kunder från CSV-filen. Returnerar antal rader som hoppades över."""
        try:
            with open(filename, "r", encoding="utf-8", newline="") as file:
                rows = list(csv.reader(file))
        except FileNotFoundError:
            raise FileNotFoundError(f"Filen '{filename}' hittades inte.")
        if not rows or rows[0] != COLUMNS:
            raise InvalidCustomerDataError("Fel rubrikrad i CSV-filen.")

        self.customers = []
        skipped = 0

        for row_number, row in enumerate(rows[1:], start=2):

            if len(row) != len(COLUMNS):
                print(f"Rad {row_number} hoppade över: fel antal kolumner")
                skipped += 1
                continue

            try:
                customer = Customer(row[0], row[1], row[2], row[3], row[4], row[5],
                                    row[6], row[7], row[8], row[9])
                self.customers.append(customer)
            # ========== CATCH: Här fångas felen från customer.py. Den felaktiga raden hoppas över och programmet fortsätter.
            except InvalidCustomerDataError as error:
                print(f"Rad {row_number} hoppade över: {error}")
                skipped += 1

        return skipped

    def write_list(self, segment_name, filename):
        """Skriver en kampanjlista för ett segment. Returnerar antal kunder."""
        customers = self.customers_in(segment_name)

        try:
            with open(filename, "w", encoding="utf-8", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["customer_id", "name", "orders_count", "returns_count"])
                for customer in customers:
                    writer.writerow([customer.customer_id, customer.name,
                                     customer.orders_count, customer.returns_count])
        except OSError as error:
            raise OSError(f"Kunde inte skriva till filen: {error}")

        return len(customers)
