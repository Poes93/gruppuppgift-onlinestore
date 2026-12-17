"""main.py: menyn som kör kampanjverktyget. Starta med: python3 main.py
Här finns bara menyn och inmatning/utskrift. Själva logiken (segment, inläsning,
filskrivning) ligger i Campaign. Felen kastas där och fångas här, så att
programmet aldrig kraschar av en dålig fil.
"""
# ========== IMPORT: Här hämtar vi det vi behöver från de andra filerna.
from campaign import Campaign
from customer import InvalidCustomerDataError
# ========== STANDARDFIL: Trycker man Enter läses kundfilen customers.csv.
DEFAULT_FILE = "data/customers.csv"

# ========== VAL 1: Läser in kundfilen. Här är try och except, så felen fångas i stället för att programmet kraschar.
def load_customers(campaign):
   """Frågar efter filnamn och läser in kunderna."""
   filename = input(f"Filnamn (Enter = {DEFAULT_FILE}): ").strip()
   if filename == "":
       filename = DEFAULT_FILE
   try:
       skipped = campaign.load_csv(filename)
   except FileNotFoundError as error:
       print("Fel:", error)
   except InvalidCustomerDataError as error:
       print("Fel:", error)
   except OSError as error:
       print("Fel:", error)
   else:
       print(f"Läste in {len(campaign.customers)} kunder, {skipped} rader hoppades över.")

# ========== VAL 2: Visar hur många kunder det är i varje segment.
def show_counts(campaign):
   """Skriver ut hur många kunder som hamnade i varje segment."""
   counts = campaign.count_per_segment()
   for name in counts:
       print(f"{name}: {counts[name]}")
   print(f"Totalt: {len(campaign.customers)}")

# ========== HJÄLPFUNKTION: Här väljer man segment 1 till 4. Används av val 3 och 4.
def choose_segment(campaign):
   """Låter användaren välja segment. Returnerar segmentet, eller None vid ogiltigt val."""
   for number, segment in enumerate(campaign.segments, start=1):
       print(f"{number}. {segment.name} ({segment.campaign_text})")
   choice = input("Välj segment: ").strip()
   if choice.isdigit() and 1 <= int(choice) <= len(campaign.segments):
       return campaign.segments[int(choice) - 1]
   print("Ogiltigt val.")
   return None

# ========== VAL 3: Visar kunderna i det segment man väljer.
def list_segment(campaign):
   """Listar kunderna i ett valt segment."""
   segment = choose_segment(campaign)
   if segment is None:
       return
   customers = campaign.customers_in(segment.name)
   if len(customers) == 0:
       print("Inga kunder i segmentet.")
   for customer in customers:
       print(customer)

# ========== VAL 4: Sparar kunderna i segmentet till en kampanjlista.
def write_campaign_list(campaign):
   """Skriver en kampanjlista för ett valt segment till en CSV-fil."""
   segment = choose_segment(campaign)
   if segment is None:
       return
   filename = "kampanj_" + segment.name.lower().replace(" ", "_") + ".csv"
   try:
       count = campaign.write_list(segment.name, filename)
   except OSError as error:
       print("Fel:", error)
   else:
       print(f"Skrev {count} kunder till {filename}.")

# ========== MAIN: Här startar programmet. Campaign skapas och håller ihop allt.
def main():
   campaign = Campaign()
   # ========== MENY-LOOPEN: Det här är en while True-loop. Menyn visas om och om igen tills man väljer 0.
   while True:
       print("\n1. Läs in kundfil")
       print("2. Visa antal per segment")
       print("3. Lista ett segment")
       print("4. Skriv kampanjlista")
       print("0. Avsluta")
       menu_choice = input("Val: ").strip()
       # ========== MENYVAL: Med if och elif kollar vi vilken siffra man skrev. Varje val kör en egen del av programmet.
       if menu_choice == "1":
           load_customers(campaign)
       elif menu_choice == "2":
           show_counts(campaign)
       elif menu_choice == "3":
           list_segment(campaign)
       elif menu_choice == "4":
           write_campaign_list(campaign)
       elif menu_choice == "0":
           print("Hej då!")
           break
       else:
           print("Ogiltigt val.")

# ========== STARTKNAPPEN: Det här gör att programmet startar när man skriver python3 main.py.
if __name__ == "__main__":
   main()