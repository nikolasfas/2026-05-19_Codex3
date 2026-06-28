from dataclasses import dataclass, field


@dataclass
class Genre:
    GenreId: int
    Name: str
    Quantity: int

    Invoices: list = field(default_factory=list)

    def __hash__(self):
        return hash(self.GenreId)

    def __eq__(self, other):
        return self.GenreId == other.GenreId

    def __str__(self):
        return self.Name