import json
from typing import Dict, Any, List

class OutputFormatter:
    """Formats the final result into the required strict JSON schema."""

    @staticmethod
    def format(fields: Dict[str, Any], missing_fields: List[str], route: str, reasoning: str) -> str:
        """
        Assembles the final JSON object.
        """
        result = {
            "extractedFields": fields,
            "missingFields": missing_fields,
            "recommendedRoute": route,
            "reasoning": reasoning
        }
        return json.dumps(result, indent=2)
