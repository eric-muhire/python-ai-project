from listings import EstateAgent, Home, Listing

kim = EstateAgent("Kim", "031-390 06 00")
listing = Listing(Home("A01", "Majorna", 50, 2_453_000), kim, 2_495_000)
print(f"Description:\n{listing.describe()}")