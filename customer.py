# customer.py
# Gör om en CSV-rad till en kontrollerad kund som resten av programmet kan använda.


# 1. Eget undantag
class InvalidCustomerDataError(Exception):
    """Kastas när kunddata inte kan konverteras till en Customer."""


# 2. Klassen Customer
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


# 3. Test
if __name__ == "__main__":
    ali = Customer("N002", "Ali Karimi", "Uppsala", "6", "5", "3120.50",    
                   "tiktok", "byxor", "2025-09-03", "2026-11-15")
    print(ali.name)
    print(ali.city)
    print(ali.orders_count)

