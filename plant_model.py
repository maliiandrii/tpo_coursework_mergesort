from dataclasses import dataclass


@dataclass
class Plant:
   name: str
   price: float
   age: int
   plant_id: int


   def __lt__(self, other: "Plant") -> bool:
       if self.price != other.price:
           return self.price > other.price
       if self.name != other.name:
            return self.name < other.name
       return self.age < other.age


   def __le__(self, other: "Plant") -> bool:
       return self == other or self < other


   def __eq__(self, other: object) -> bool:
       if not isinstance(other, Plant):
           return NotImplemented
       return self.price == other.price and self.name == other.name and self.age == other.age


   def __repr__(self) -> str:
       return f"Plant(id={self.plant_id}, name={self.name!r}, price={self.price:.2f}, age={self.age})"
   