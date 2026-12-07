import csv

from customer import
from segments import

class Campaign:
    def __init__(self):
        self.segments = [FrequentReturner(), OneTimeBuyer(), BigSpender(), OtherCustomer()]
        self.customers = []
        self.groups = {} 

      