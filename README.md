# Autonomous Insurance Claims Processing Agent

## Project Overview
This project implements an autonomous agent designed for the insurance industry to process First Notice of Loss (FNOL) documents. It utilizes a modular, deterministic pipeline that leverages the Gemini API for high-accuracy information extraction while maintaining strict human-defined business rules for decision-making.

## Problem Statement
Insurance claims processing is often delayed by manual entry, missing information, and complex routing requirements. This agent automates the initial intake phase by:
1. Extracting structured data from unstructured documents (PDF/TXT).
2. Validating the completeness of mandatory information.
3. Routing claims based on deterministic logic (Fast-track, Investigation, Specialist, etc.).
4. Providing transparent, rule-based justifications for every routing decision.

## Architecture
The system follows a linear, auditable pipeline:
- **Document Loader**: Standardizes file access.
- **Text Extractor**: Handles OCR-like extraction from PDF and normalization.
- **Gemini Extractor**: Isolates LLM usage to pure information extraction (Zero-shot JSON).
- **Validator**: Checks for data integrity (missing fields/inconsistencies).
- **Router**: Applies strict priority-ordered business rules.
- **Explanation Generator**: Decouples logic from natural language justification.
- **Output Formatter**: Ensures strict JSON schema compliance.

### Why Gemini is Isolated
To ensure **explainability** and **determinism**, Gemini is strictly forbidden from making routing decisions. Routing is handled by Python code (`router.py`), ensuring that identical inputs always result in identical routes, a critical requirement for regulatory compliance in insurance.

## Tech Stack
- **Python 3.10+**: Core language.
- **Google Gemini API**: Information extraction.
- **pdfplumber/PyPDF2**: PDF parsing.
- **python-dotenv**: Configuration management.

## Folder Structure
```text
claims_agent/
├── data/               # Sample FNOL inputs
├── prompts/            # LLM prompt templates
└── src/                # Modular source code
    ├── main.py         # Entry point
    ├── router.py       # Business logic
    └── ...             # Component modules
```

## Setup Instructions
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file based on `.env.example` and add your `GOOGLE_API_KEY`.

## How to Run
Run the agent on a sample document:
```bash
python src/main.py data/sample_fnol.txt
```

## Sample Output
```json
{
  "extractedFields": {
    "policy_number": "POL-99388271",
    "claim_type": "collision",
    "estimated_damage": 12500,
    ...
  },
  "missingFields": [],
  "recommendedRoute": "Investigation Flag",
  "reasoning": "Potential red flags detected in the incident description (keywords related to fraud or inconsistency)."
}
```

## Future Enhancements
- **Multi-agent Orchestration**: Separate agents for damage assessment images.
- **OCR for Scanned PDFs**: Integrate Tesseract or Google Cloud Vision.
- **Confidence Scoring**: Require manual review if LLM confidence is low.
- **FastAPI Deployment**: Expose the pipeline as a RESTful service.
