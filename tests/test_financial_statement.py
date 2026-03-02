"""決算書生成テスト / Tests for financial statement document generation."""

import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from document_generator import DocumentGenerator, FinancialStatement
from document_generator.models import BalanceSheetItem


@pytest.fixture
def generator() -> DocumentGenerator:
    return DocumentGenerator()


@pytest.fixture
def sample_statement() -> FinancialStatement:
    return FinancialStatement(
        company_name="株式会社テスト商事",
        fiscal_year_start=date(2023, 4, 1),
        fiscal_year_end=date(2024, 3, 31),
        items=[
            # 資産 / Assets
            BalanceSheetItem("現金及び預金", Decimal("5000000"), "asset"),
            BalanceSheetItem("売掛金", Decimal("3000000"), "asset"),
            BalanceSheetItem("棚卸資産", Decimal("2000000"), "asset"),
            BalanceSheetItem("固定資産", Decimal("10000000"), "asset"),
            # 負債 / Liabilities
            BalanceSheetItem("買掛金", Decimal("2000000"), "liability"),
            BalanceSheetItem("短期借入金", Decimal("3000000"), "liability"),
            BalanceSheetItem("長期借入金", Decimal("5000000"), "liability"),
            # 純資産 / Equity
            BalanceSheetItem("資本金", Decimal("5000000"), "equity"),
            BalanceSheetItem("利益剰余金", Decimal("5000000"), "equity"),
        ],
    )


def test_financial_statement_generation_returns_string(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    assert isinstance(result, str)
    assert len(result) > 0


def test_financial_statement_contains_company_name(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    assert "株式会社テスト商事" in result


def test_financial_statement_contains_fiscal_year(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    assert "2023年04月01日" in result
    assert "2024年03月31日" in result


def test_financial_statement_contains_assets(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    assert "現金及び預金" in result
    assert "売掛金" in result
    assert "棚卸資産" in result
    assert "固定資産" in result


def test_financial_statement_contains_liabilities(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    assert "買掛金" in result
    assert "短期借入金" in result
    assert "長期借入金" in result


def test_financial_statement_contains_equity(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    assert "資本金" in result
    assert "利益剰余金" in result


def test_financial_statement_contains_totals(
    generator: DocumentGenerator, sample_statement: FinancialStatement
) -> None:
    result = generator.generate_financial_statement(sample_statement)
    # total assets: 5M + 3M + 2M + 10M = 20,000,000
    assert "20,000,000" in result


def test_financial_statement_calculations(sample_statement: FinancialStatement) -> None:
    assert sample_statement.total_assets == Decimal("20000000")
    assert sample_statement.total_liabilities == Decimal("10000000")
    assert sample_statement.total_equity == Decimal("10000000")


def test_financial_statement_balanced(sample_statement: FinancialStatement) -> None:
    # Assets = Liabilities + Equity (基本的な会計等式)
    assert sample_statement.total_assets == sample_statement.total_liabilities + sample_statement.total_equity
