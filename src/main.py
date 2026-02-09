import sys
import logging
import argparse
from typing import Dict, Any

from document_loader import DocumentLoader
from text_extractor import TextExtractor
from gemini_extractor import GeminiExtractor
from validator import Validator
from router import Router
from explanation import ExplanationGenerator
from output_formatter import OutputFormatter

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def process_claim(file_path: str) -> str:
    """
    Orchestrates the end-to-end claims processing pipeline.
    """
    logger.info(f"Starting processing for: {file_path}")

    # 1. Document Loading
    content = DocumentLoader.load(file_path)
    if not content:
        return '{"error": "Failed to load document"}'
    
    extension = DocumentLoader.get_extension(file_path)

    # 2. Text Extraction & Normalization
    extractor = TextExtractor()
    raw_text = extractor.extract(content, extension)
    normalized_text = extractor.normalize(raw_text)
    
    if not normalized_text:
        return '{"error": "No text extracted from document"}'

    # 3. Gemini-based Field Extraction
    try:
        gemini = GeminiExtractor()
        extracted_fields = gemini.extract_fields(normalized_text)
    except Exception as e:
        logger.error(f"Extraction failed: {e}")
        return f'{{"error": "LLM extraction failed: {str(e)}"}}'

    # 4. Field Validation
    validator = Validator()
    missing_fields = validator.validate(extracted_fields)
    
    # 5. Rule-Based Routing
    router = Router()
    recommended_route = router.route(extracted_fields, missing_fields)

    # 6. Explanation Generation
    explanation = ExplanationGenerator.generate(recommended_route, extracted_fields, missing_fields)

    # 7. Final JSON Output
    final_output = OutputFormatter.format(
        extracted_fields,
        missing_fields,
        recommended_route,
        explanation
    )
    
    return final_output

def main():
    parser = argparse.ArgumentParser(description="Autonomous Insurance Claims Processing Agent")
    parser.add_argument("file_path", help="Path to the FNOL document (PDF or TXT)")
    args = parser.parse_args()

    try:
        result = process_claim(args.file_path)
        print(result)
    except Exception as e:
        logger.error(f"Process failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
