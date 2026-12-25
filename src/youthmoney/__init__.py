"""Youth money and technology: checks and simple mathematics for published figures."""

from .claims import load_claims, value
from .money import emi, expected_result, max_loan, sip_value

__all__ = [
    "emi", "expected_result", "load_claims", "max_loan", "sip_value", "value",
]
__version__ = "0.1.0"
