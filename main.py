from resume_parser.extractors.name import NameExtractor
from resume_parser.extractors.email import EmailExtractor
from resume_parser.extractors.skills import SkillsExtractor
from resume_parser.framework.resume_extractor import ResumeExtractor
from resume_parser.framework.resume_parser_framework import ResumeParserFramework

extractors = {
    "name": NameExtractor(),
    "email": EmailExtractor(),
    "skills": SkillsExtractor()
}

resume_extractor = ResumeExtractor(extractors)
framework = ResumeParserFramework(resume_extractor)

# Example: Word resume
word_result = framework.parse_resume("examples/sample_resume.docx")
print(word_result)

# Example: PDF resume
pdf_result = framework.parse_resume("examples/sample_resume.pdf")
print(pdf_result)
