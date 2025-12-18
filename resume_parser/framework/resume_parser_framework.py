from resume_parser.parsers.pdf_parser import PDFParser
from resume_parser.parsers.word_parser import WordParser
from resume_parser.framework.resume_extractor import ResumeExtractor

class ResumeParserFramework:
    def __init__(self, extractor: ResumeExtractor):
        self.extractor = extractor

    def parse_resume(self, file_path: str):
        if file_path.endswith(".pdf"):
            parser = PDFParser()
        elif file_path.endswith(".docx"):
            parser = WordParser()
        else:
            raise ValueError("Unsupported file type")

        text = parser.parse(file_path)
        return self.extractor.extract(text)
