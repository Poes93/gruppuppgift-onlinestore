import csv
from customer import 
from segments import FrequentReturner, OneTimeBuyer, BigSpender, OtherCustomer

COLUMNS = ["customer_id", "name", "city", "orders_count", "returns_count", "total_spend"]


class Campaign:
    def __init__(self):
        self.segments = [FrequentReturner(), OneTimeBuyer(), BigSpender(), OtherCustomer()]
        self.customers = []

    def segment_for(self, customer):
        for segment in self.segments:
            if segment.matches(customer):
                return segment
        return None

    def place_all(self):
        placed = {}
        for segment in self.segments:
            placed[segment.name] = []
        for customer in self.customers:
            segment = self.segment_for(customer)
            if segment is not None:
                placed[segment.name].append(customer)
        return placed

    def customers_in(self, segment_name):
        placed = self.place_all()
        return placed[segment_name]

    def count_per_segment(self):
        placed = self.place_all()
        counts = {}
        for name in placed:
            counts[name] = len(placed[name])
        return counts

    def load_csv(self, filename):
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
                print(f"Rad {row_number} hoppades över: fel antal kolumner")
                skipped += 1
                continue
            try:
                customer = Customer(row[0], row[1], row[2], row[3], row[4], row[5])
                self.customers.append(customer)
            except InvalidCustomerDataError as error:
                print(f"Rad {row_number} hoppades över: {error}")
                skipped += 1

        return skipped

    def write_list(self, segment_name, filename):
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