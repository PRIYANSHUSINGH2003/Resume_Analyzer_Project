"""Parser implementations selected through a Factory."""
from abc import ABC, abstractmethod
from io import BytesIO
from pathlib import Path
from docx import Document
from pypdf import PdfReader


class ResumeParser(ABC):
    @abstractmethod
    def parse(self, content: bytes) -> str:
        raise NotImplementedError


class TextParser(ResumeParser):
    def parse(self, content: bytes) -> str:
        try:
            return content.decode("utf-8-sig").strip()
        except UnicodeDecodeError as exc:
            raise ValueError("TXT file must use UTF-8 encoding.") from exc


class PdfParser(ResumeParser):
    def parse(self, content: bytes) -> str:
        try:
            reader = PdfReader(BytesIO(content))
            if reader.is_encrypted:
                raise ValueError("Password-protected PDF files are not supported.")
            return "\n".join((page.extract_text() or "") for page in reader.pages).strip()
        except ValueError:
            raise
        except Exception as exc:
            raise ValueError("The PDF could not be read. Upload a valid, text-based PDF.") from exc


class DocxParser(ResumeParser):
    def parse(self, content: bytes) -> str:
        try:
            document = Document(BytesIO(content))
            paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
            for table in document.tables:
                for row in table.rows:
                    paragraphs.append(" | ".join(cell.text for cell in row.cells))
            return "\n".join(paragraphs).strip()
        except Exception as exc:
            raise ValueError("The DOCX file could not be read. Upload a valid .docx document.") from exc


class ParserFactory:
    _parsers = {".txt": TextParser, ".pdf": PdfParser, ".docx": DocxParser}

    @classmethod
    def create(cls, filename: str) -> ResumeParser:
        extension = Path(filename).suffix.lower()
        parser_type = cls._parsers.get(extension)
        if parser_type is None:
            raise ValueError("Unsupported file type. Upload a .txt, .pdf, or .docx file.")
        return parser_type()
