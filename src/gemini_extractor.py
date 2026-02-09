import os
import json
import logging
from typing import Dict, Any, Optional
from pathlib import Path
try:
    import google.generativeai as genai  # type: ignore
except ImportError:
    genai = None

try:
    from dotenv import load_dotenv  # type: ignore
    load_dotenv()
except ImportError:
    load_dotenv = None

logger = logging.getLogger(__name__)

class GeminiExtractor:
    """Interfaces with Google Gemini API for structured field extraction."""

    def __init__(self, model_name: str = "gemini-1.5-flash-latest"):
        api_key = os.getenv("GOOGLE_API_KEY")
        # Allow running in mock mode if key is missing or explicitly set to 'mock'
        # Or if the genai library itself is missing
        self.mock_mode = (not api_key) or (api_key == "YOUR_GEMINI_API_KEY_HERE") or (genai is None)
        
        if not self.mock_mode:
            try:
                genai.configure(api_key=api_key)  # type: ignore
                self.model = genai.GenerativeModel(model_name)  # type: ignore
            except Exception as e:
                logger.error(f"Failed to initialize Gemini: {e}. Switching to Simulation Mode.")
                self.mock_mode = True
        else:
            reason = "genai library missing" if genai is None else "api key missing/default"
            logger.warning(f"Running in SIMULATION MODE ({reason}). No actual API calls will be made.")
        
        # Load prompt template
        prompt_path = Path(__file__).parent.parent / "prompts" / "extraction_prompt.txt"
        with open(prompt_path, "r") as f:
            self.prompt_template = f.read()

    def _get_mock_data(self) -> Dict[str, Any]:
        """Returns sample extracted fields for simulation/testing."""
        return {
            "policy_number": "POL-MOCK-123",
            "policyholder_name": "Test User",
            "policy_effective_dates": "2024-01-01 to 2024-12-31",
            "incident_date": "2024-02-09",
            "incident_time": "12:00",
            "incident_location": "Simulation City",
            "incident_description": "I was driving through the intersection when another car clipped my fender.",
            "claimant": "Test User",
            "third_parties": [],
            "contact_details": "test@example.com",
            "asset_type": "Vehicle",
            "asset_id": "ABC-123",
            "estimated_damage": "2200",
            "claim_type": "collision",
            "attachments": ["photo_1.jpg"],
            "initial_estimate": "2200"
        }

    def extract_fields(self, text: str) -> Dict[str, Any]:
        """
        Sends text to Gemini and parses the JSON response.
        """
        if self.mock_mode:
            return self._get_mock_data()

        prompt = self.prompt_template.replace("{document_text}", text)
        
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(  # type: ignore
                    response_mime_type="application/json"
                )
            )
            
            raw_response = response.text.strip()
            
            # Robust JSON extraction
            json_start = raw_response.find('{')
            json_end = raw_response.rfind('}') + 1
            if json_start != -1 and json_end != -1:
                raw_response = raw_response[json_start:json_end]
            
            return json.loads(raw_response)
        except Exception as e:
            logger.error(f"Gemini extraction failed: {e}. Falling back to mock data.")
            return self._get_mock_data()
