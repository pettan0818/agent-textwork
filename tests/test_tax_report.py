"""税務申告書生成テスト / Tests for tax report document generation."""

import sys
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from document_generator import DocumentGenerator, TaxReport
from document_generator.models import TaxItem


@pytest.fixture
def generator() -> DocumentGenerator:
    return DocumentGenerator()


@pytest.fixture
def sample_tax_report() -> TaxReport:
    return TaxReport(
        report_type="所得税確定申告書",
        fiscal_year=2023,
        taxpayer_name="山田 太郎",
        taxpayer_id="1234-5678-9012",
        taxpayer_address="東京都新宿区新宿3-3-3",
        items=[
            TaxItem("給与所得", Decimal("5000000"), deductible=False),
            TaxItem("事業所得", Decimal("2000000"), deductible=False),
            TaxItem("給与所得控除", Decimal("1440000"), deductible=True),
            TaxItem("基礎控除", Decimal("480000"), deductible=True),
            TaxItem("社会保険料控除", Decimal("700000"), deductible=True),
        ],
        notes="青色申告特別控除を適用しています。",
    )


def test_tax_report_generation_returns_string(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert isinstance(result, str)
    assert len(result) > 0


def test_tax_report_contains_report_type(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert "所得税確定申告書" in result


def test_tax_report_contains_fiscal_year(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert "2023" in result


def test_tax_report_contains_taxpayer_info(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert "山田 太郎" in result
    assert "1234-5678-9012" in result


def test_tax_report_contains_income_items(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert "給与所得" in result
    assert "事業所得" in result


def test_tax_report_contains_deduction_items(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert "給与所得控除" in result
    assert "基礎控除" in result
    assert "社会保険料控除" in result


def test_tax_report_contains_taxable_income(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    # taxable = (5,000,000 + 2,000,000) - (1,440,000 + 480,000 + 700,000) = 4,380,000
    assert "4,380,000" in result


def test_tax_report_contains_notes(generator: DocumentGenerator, sample_tax_report: TaxReport) -> None:
    result = generator.generate_tax_report(sample_tax_report)
    assert "青色申告特別控除を適用しています。" in result


def test_tax_report_calculations(sample_tax_report: TaxReport) -> None:
    assert sample_tax_report.gross_income == Decimal("7000000")
    assert sample_tax_report.total_deductions == Decimal("2620000")
    assert sample_tax_report.taxable_income == Decimal("4380000")
