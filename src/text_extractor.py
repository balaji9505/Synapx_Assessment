import io
import logging
import re
from typing import Optional, List

try:
    import pdfplumber  # type: ignore
except ImportError:
    pdfplumber = None

try:
    from PyPDF2 import PdfReader  # type: ignore
except ImportError:
    PdfReader = None

logger = logging.getLogger(__name__)

class TextExtractor:
    """Extracts and normalizes text from PDF and TXT documents."""

    def extract(self, content: bytes, extension: str) -> str:
        """
        Extracts raw text based on file type.
        """
        if extension == ".txt":
            return content.decode("utf-8", errors="ignore")
        elif extension == ".pdf":
            return self._extract_pdf(content)
        else:
            logger.warning(f"Unsupported extension: {extension}")
            return ""

    def _extract_pdf(self, content: bytes) -> str:
        """Uses pdfplumber as primary and PyPDF2 as fallback."""
        text_parts: List[str] = []
        
        # Primary: pdfplumber
        if pdfplumber:
            try:
                with pdfplumber.open(io.BytesIO(content)) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text_parts.append(str(page_text))
            except Exception as e:
                logger.warning(f"pdfplumber execution failed: {e}")
        else:
            logger.error("pdfplumber is not installed. Skipping primary extraction.")

        # Fallback: PyPDF2 (only if pdfplumber didn't yield enough text)
        if not text_parts and PdfReader:
            logger.info("Falling back to PyPDF2 extraction.")
            try:
                reader = PdfReader(io.BytesIO(content))
                for page in reader.pages:
                    pdf_text = page.extract_text()
                    if pdf_text:
                        text_parts.append(str(pdf_text))
            except Exception as e:
                logger.error(f"PyPDF2 extraction failed: {e}")
        elif not PdfReader:
            logger.error("PyPDF2 is not installed. Fallback unavailable.")
        
        return "\n".join(text_parts)

    def normalize(self, text: str) -> str:
        """Normalizes text by removing extra whitespace and special characters."""
        # Replace multiple spaces/newlines with single ones
        text = re.sub(r'\s+', ' ', text)
        # Remove non-printable characters or artifacts if necessary
        text = text.strip()
        return text
