from dataclasses import dataclass

@dataclass
class Document:
    name: str
    kind: str
    text: str

    def word_count(self) -> int:
        return len(self.text.split())

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "kind": self.kind,
            "words": self.word_count(),
            "text": self.text,
        }
