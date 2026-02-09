import logging
import re
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class Router:
    """Strictly rule-based routing engine for insurance claims."""

    FRAUD_KEYWORDS = ["fraud", "staged", "inconsistent"]

    def _parse_damage(self, value: Any) -> float:
        """Helper to parse currency strings to float."""
        if value is None:
            return 0.0
        if isinstance(value, (int, float)):
            return float(value)
        # Remove $, commas, and non-numeric chars except decimal point
        try:
            clean_val = re.sub(r'[^\d.]', '', str(value))
            return float(clean_val) if clean_val else 0.0
        except ValueError:
            return 0.0

    def route(self, fields: Dict[str, Any], missing_fields: List[str]) -> str:
        """
        Applies routing rules in exact priority order.
        """
        # Rule 1: Missing Mandatory Fields
        if missing_fields:
            return "Manual Review"

        # Rule 2: Fraud Detection
        description = (fields.get("incident_description") or "").lower()
        if any(keyword in description for keyword in self.FRAUD_KEYWORDS):
            return "Investigation Flag"

        # Rule 3: Injury Claims
        claim_type = (fields.get("claim_type") or "").lower()
        if "injury" in claim_type:
            return "Specialist Queue"

        # Rule 4: Small Claims (Fast-track)
        damage = self._parse_damage(fields.get("estimated_damage") or fields.get("initial_estimate"))
            
        if 0 < damage < 25000:
            return "Fast-track"

        # Rule 5: Default
        return "Standard Processing"
