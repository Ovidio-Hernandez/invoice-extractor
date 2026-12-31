from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class Extracted[T](BaseModel):
    """A value read from the document, plus the text it came from."""

    value: T | None = None
    source_text: str | None = None


class Invoice(BaseModel):
    """Invoice data extracted from one document."""

    supplier: Extracted[str] = Field(default_factory=Extracted[str])
    issue_date: Extracted[date] = Field(default_factory=Extracted[date])
    currency: Extracted[str] = Field(default_factory=Extracted[str])
    total: Extracted[Decimal] = Field(default_factory=Extracted[Decimal])

    @property
    def review_reasons(self) -> list[str]:
        """One reason per missing field."""
        reasons = []
        if self.supplier.value is None:
            reasons.append("supplier is missing")
        if self.issue_date.value is None:
            reasons.append("issue date is missing")
        if self.currency.value is None:
            reasons.append("currency is missing")
        if self.total.value is None:
            reasons.append("total is missing")
        return reasons

    @property
    def needs_review(self) -> bool:
        """True when there is at least one reason."""
        return len(self.review_reasons) > 0
