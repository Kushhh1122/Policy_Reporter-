from abc import ABC, abstractmethod

class FileParser(ABC):
    @abstractmethod
    def parse(self, file_path: str) -> str:
        """Parse file and return raw text"""
        pass
