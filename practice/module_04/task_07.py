from listings import EstateAgent, Home, Listing

kim = EstateAgent("Kim", "031-390 06 00")
first = Listing(Home("A01", "Majorna", 50, 2_453_000), kim, 2_495_000)
second = Listing(Home("A17", "Majorna", 80, 3_173_000), kim, 3_195_000)

kim.phone = "031-390 06 01"
print("Phone via the first listing:", first.agent.phone)
print("\nPhone via the second listing:", second.agent.phone)