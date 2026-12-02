"""Data models."""

from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    marks: dict[str, float] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {"name": self.name, "marks": self.marks}

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(name=data["name"], marks=data["marks"])