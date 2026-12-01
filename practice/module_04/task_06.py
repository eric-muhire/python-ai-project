from listings import EstateAgent, Home, Listing

kim = EstateAgent("Kim", "031-390 06 00")
a01 = Home("A01", "Majorna", 50, 2_453_000)
listing = Listing(a01, kim, 2_495_000)

print(f"District: {listing.home.district}")
print(f"\nAgent: {listing.agent.name}")
print(f"\nAsking price: {listing.asking_price:,}")