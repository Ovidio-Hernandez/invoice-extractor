from datetime import date
from decimal import Decimal

from app.schema import Extracted, Invoice


def test_complete_invoice_does_not_need_review():
    invoice = Invoice(
        supplier=Extracted[str](value="Ferretería El Sol"),
        issue_date=Extracted[date](value=date(2026, 12, 30)),
        currency=Extracted[str](value="GTQ"),
        total=Extracted[Decimal](value=Decimal("1250.00")),
    )

    assert invoice.needs_review is False
    assert invoice.review_reasons == []


def test_missing_issue_date_needs_review():
    invoice = Invoice(
        supplier=Extracted[str](value="Ferretería El Sol"),
        currency=Extracted[str](value="GTQ"),
        total=Extracted[Decimal](value=Decimal("1250.00")),
    )

    assert invoice.issue_date.value is None
    assert invoice.needs_review is True
    assert invoice.review_reasons == ["issue date is missing"]
