from resume_parser.framework.resume_extractor import ResumeExtractor
from resume_parser.framework.resume_parser_framework import ResumeParserFramework
from resume_parser.extractors.name import NameExtractor
from resume_parser.extractors.email import EmailExtractor
from resume_parser.extractors.skills import SkillsExtractor

def test_framework_initialization():
    extractors = {
        "name": NameExtractor(),
        "email": EmailExtractor(),
        "skills": SkillsExtractor()
    }
    framework = ResumeParserFramework(ResumeExtractor(extractors))
    assert framework is not None
