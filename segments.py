class Segment:
    def __init__(self, name, description, campaign_text):
        self.name = name
        self.description = description
        self.campaign_text = campaign_text

    def matches(self, customer):
        return False

    def __str__(self):
        return f"{self.name} - {self.description}"
 
class FrequentReturner(Segment):
    def __init__(self, name, description, campaign_text):
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
      if customer.orders_count >= 2 and customer.return_rate >= 0.5:
          return True
      else:
          return False

class OneTimeBuyer(Segment):
    def __init__(self, name, description, campaign_text):
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
      if customer.orders_count == 1:
          return True
      else:
          return False

class BigSpender(Segment):
    def __init__(self, name, description, campaign_text):
        super().__init__(name, description, campaign_text)

    def matches(self, customer):
      if customer.total_spend >= 5000:
          return True
      else:
          return False

class OtherCustomer(Segment):
    def __init__(self, name, description, campaign_text):
       super().__init__(name, description, campaign_text)
   
    def matches(self, customer):
        return True


if __name__ == "__main__":
    segments = [
        FrequentReturner("Flitig returnerare", "minst 2 order och returandel minst 0,5", "Storleksguide, ingen rabatt"),
        OneTimeBuyer("Engångskund", "exakt 1 order", "Rabatt på andra köpet"),
        BigSpender("Storköpare", "köp för minst 5000 kr", "Förtur till rean"),
        OtherCustomer("Övriga", "alla som blir kvar", "Ingen kampanj"),
    ]
    for segment in segments:
        print(segment)