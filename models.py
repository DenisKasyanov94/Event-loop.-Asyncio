from dataclasses import dataclass

@dataclass
class Character:
    id: int
    name: str
    birth_year: str
    eye_color: str
    gender: str
    hair_color: str
    homeworld: str
    mass: str
    skin_color: str