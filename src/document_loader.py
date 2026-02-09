import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

class DocumentLoader:
    """Handles loading of FNOL documents (PDF, TXT)."""

    @staticmethod
    def load(file_path: str) -> Optional[bytes]:
        """
        Loads the content of a file as bytes.
        
        Args:
            file_path: Path to the document.
            
        Returns:
            The raw bytes of the file or None if it fails.
        """
        path = Path(file_path)
        if not path.exists():
            logger.error(f"File not found: {file_path}")
            return None
        
        try:
            with open(path, "rb") as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading file {file_path}: {e}")
            return None

    @staticmethod
    def get_extension(file_path: str) -> str:
        """Returns the file extension in lowercase (e.g., '.pdf')."""
        return Path(file_path).suffix.lower()
