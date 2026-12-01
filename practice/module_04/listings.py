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