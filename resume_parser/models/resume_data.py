from dataclasses import dataclass
from typing import List, Optional

@dataclass
class ResumeData:
    name: Optional[str]
    email: Optional[str]
    skills: List[str]
