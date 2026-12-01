from dataclasses import dataclass


@dataclass
class Home:
    listing_id: str
    district: str
    living_area: int
    price: int
    elevator_id: str = "unknown"

    def price_per_sqm(self):
        return self.price/self.living_area

@dataclass(frozen=True)
class Locations:
    latitude: float
    longitude: float

@dataclass
class EstateAgent:
    name: str
    phone: str


@dataclass
class Listing:
    home: Home
    agent: EstateAgent
    asking_price: int

    def describe(self):
        return(
        f"{self.home.listing_id} in {self.home.district}, "
        f"{self.asking_price:,} SEK, "
        f"call {self.agent.name} on {self.agent.phone}"

    )