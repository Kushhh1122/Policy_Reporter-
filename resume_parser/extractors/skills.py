import spacy
from .base import FieldExtractor

class SkillsExtractor(FieldExtractor):
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def extract(self, text: str) -> list[str]:
        doc = self.nlp(text)
        skills = set()

        for ent in doc.ents:
            if ent.label_ in {"ORG", "PRODUCT", "SKILL"}:
                skills.add(ent.text)

        return list(skills)
