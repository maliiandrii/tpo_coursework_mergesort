import random
from plant_model import Plant


PLANT_NAMES = [
   "Rose", "Tulip", "Orchid", "Cactus", "Fern", "Lily", "Daisy",
   "Sunflower", "Lavender", "Mint", "Basil", "Aloe", "Bamboo",
   "Jasmine", "Violet", "Poppy", "Iris", "Sage", "Thyme", "Palm",
]


def generate_plants(n: int, seed: int = 42) -> list[Plant]:
   rng = random.Random(seed)
   return [
       Plant(
           name=rng.choice(PLANT_NAMES),
           price=round(rng.uniform(1.0, 500.0), 2),
           age=rng.randint(1, 50),
           plant_id=i,
       )
       for i in range(n)
   ]


def is_sorted(data: list[Plant]) -> bool:
   return all(data[i] <= data[i + 1] for i in range(len(data) - 1))


def verify_correctness(original: list[Plant], sorted_data: list[Plant]) -> bool:
   if len(original) != len(sorted_data):
       return False
   if sorted(p.plant_id for p in original) != sorted(p.plant_id for p in sorted_data):
       return False
   return is_sorted(sorted_data)
