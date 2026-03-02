"""請求書生成テスト / Tests for invoice document generation."""

import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from document_generator import DocumentGenerator, Invoice
from document_generator.models import InvoiceItem


@pytest.fixture
def generator() -> DocumentGenerator:
    return DocumentGenerator()


@pytest.fixture
def sample_invoice() -> Invoice:
    return Invoice(
        invoice_number="INV-2024-001",
        issue_date=date(2024, 4, 1),
        due_date=date(2024, 4, 30),
        seller_name="株式会社サンプル",
        seller_address="東京都千代田区丸の内1-1-1",
        seller_registration_number="T1234567890123",
        buyer_name="サンプル商事株式会社",
        buyer_address="大阪府大阪市北区梅田2-2-2",
        items=[
            InvoiceItem(
                description="会計コンサルティング",
                quantity=Decimal("10"),
                unit_price=Decimal("50000"),
                tax_rate=Decimal("0.10"),
            ),
            InvoiceItem(
                description="税務申告書作成",
                quantity=Decimal("1"),
                unit_price=Decimal("100000"),
                tax_rate=Decimal("0.10"),
            ),
        ],
        notes="お振込みの際は下記口座にお願いいたします。",
    )


def test_invoice_generation_returns_string(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert isinstance(result, str)
    assert len(result) > 0


def test_invoice_contains_invoice_number(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert "INV-2024-001" in result


def test_invoice_contains_seller_info(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert "株式会社サンプル" in result
    assert "T1234567890123" in result


def test_invoice_contains_buyer_info(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert "サンプル商事株式会社" in result


def test_invoice_contains_line_items(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert "会計コンサルティング" in result
    assert "税務申告書作成" in result


def test_invoice_contains_totals(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    # subtotal: 10 * 50,000 + 1 * 100,000 = 600,000
    # tax: 600,000 * 0.10 = 60,000
    # total: 660,000
    assert "600,000" in result
    assert "60,000" in result
    assert "660,000" in result


def test_invoice_contains_dates(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert "2024年04月01日" in result
    assert "2024年04月30日" in result


def test_invoice_contains_notes(generator: DocumentGenerator, sample_invoice: Invoice) -> None:
    result = generator.generate_invoice(sample_invoice)
    assert "お振込みの際は下記口座にお願いいたします。" in result


def test_invoice_item_calculations() -> None:
    item = InvoiceItem(
        description="テスト品目",
        quantity=Decimal("5"),
        unit_price=Decimal("10000"),
        tax_rate=Decimal("0.10"),
    )
    assert item.subtotal == Decimal("50000")
    assert item.tax_amount == Decimal("5000")
    assert item.total == Decimal("55000")


def test_invoice_totals() -> None:
    invoice = Invoice(
        invoice_number="INV-001",
        issue_date=date(2024, 1, 1),
        due_date=date(2024, 1, 31),
        seller_name="売り手",
        seller_address="東京都",
        seller_registration_number="T0000000000000",
        buyer_name="買い手",
        buyer_address="大阪府",
        items=[
            InvoiceItem("品目A", Decimal("2"), Decimal("1000")),
            InvoiceItem("品目B", Decimal("3"), Decimal("2000")),
        ],
    )
    assert invoice.subtotal == Decimal("8000")
    assert invoice.tax_amount == Decimal("800")
    assert invoice.total == Decimal("8800")
