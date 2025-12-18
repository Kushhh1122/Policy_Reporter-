from resume_parser.models.resume_data import ResumeData

class ResumeExtractor:
    def __init__(self, extractors: dict):
        self.extractors = extractors

    def extract(self, text: str) -> ResumeData:
        return ResumeData(
            name=self.extractors["name"].extract(text),
            email=self.extractors["email"].extract(text),
            skills=self.extractors["skills"].extract(text),
        )
