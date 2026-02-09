import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class ExplanationGenerator:
    """Generates human-readable, deterministic justifications for routing decisions."""

    @staticmethod
    def generate(route: str, fields: Dict[str, Any], missing_fields: List[str]) -> str:
        """
        Generates reasoning based on the chosen route and supporting data.
        """
        if route == "Manual Review":
            return f"Claim requires manual review due to missing mandatory fields: {', '.join(missing_fields)}."

        if route == "Investigation Flag":
            return "Potential red flags detected in the incident description (keywords related to fraud or inconsistency)."

        if route == "Specialist Queue":
            return "Claim involves personal injury, requiring specialized handling."

        if route == "Fast-track":
            damage = fields.get("estimated_damage") or "N/A"
            return f"Claim eligible for fast-track processing as estimated damage ({damage}) is below the $25,000 threshold."

        return "Claim routed for standard processing as it meets all criteria and does not trigger special filters."
