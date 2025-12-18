from .base import FieldExtractor

class NameExtractor(FieldExtractor):
    def extract(self, text: str) -> str | None:
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return lines[0] if lines else None
