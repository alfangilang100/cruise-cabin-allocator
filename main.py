"""Alokasi kabin kapal pesiar untuk rombongan penumpang."""
from dataclasses import dataclass, field

@dataclass
class Cabin:
    number: str
    deck: int
    capacity: int
    guests: list = field(default_factory=list)

    @property
    def free(self):
        return self.capacity - len(self.guests)

def allocate(cabins, passengers):
    waiting = []
    for name in passengers:
        cabin = next((c for c in cabins if c.free > 0), None)
        if cabin:
            cabin.guests.append(name)
        else:
            waiting.append(name)
    return waiting

if __name__ == "__main__":
    cabins = [Cabin("701", 7, 2), Cabin("702", 7, 2), Cabin("801", 8, 4)]
    waiting = allocate(cabins, ["Alfan", "Budi", "Citra", "Dedi", "Eka", "Fajar", "Gita", "Hadi", "Intan"])
    for cabin in cabins:
        print(f"Kabin {cabin.number} (dek {cabin.deck}): {', '.join(cabin.guests)}")
    print("Daftar tunggu:", ", ".join(waiting) or "-")
