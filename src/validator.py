import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class Validator:
    """Validates extracted fields for completeness and obvious inconsistencies."""

    MANDATORY_FIELDS = [
        "claim_type",
        "attachments",
        "initial_estimate"
    ]

    def validate(self, fields: Dict[str, Any]) -> List[str]:
        """
        Identifies missing mandatory fields.
        Returns a list of missing field names.
        """
        missing = []
        
        for field in self.MANDATORY_FIELDS:
            value = fields.get(field)
            # Special check for initial_estimate/estimated_damage as they are interchangeable
            if field == "initial_estimate" and value is None:
                value = fields.get("estimated_damage")
                
            # Check for null, empty string, or empty list
            if value is None:
                missing.append(field)
            elif isinstance(value, list) and not value:
                missing.append(field)
            elif isinstance(value, str) and not value.strip():
                missing.append(field)
        
        return missing

    def check_inconsistencies(self, fields: Dict[str, Any]) -> List[str]:
        """
        Performs basic consistency checks (e.g., dates in range, matching parties).
        Returns a list of inconsistency descriptions.
        """
        inconsistencies = []
        
        # Example: Incident date vs policy effective dates (logic placeholder)
        # For this prototype, we'll keep it simple as per requirements.
        
        return inconsistencies
