"""会計・税務ドキュメントのデータモデル / Data models for accounting & tax documents."""

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional


@dataclass
class InvoiceItem:
    """請求書明細 / Invoice line item."""

    description: str
    quantity: Decimal
    unit_price: Decimal
    tax_rate: Decimal = Decimal("0.10")

    @property
    def subtotal(self) -> Decimal:
        return self.quantity * self.unit_price

    @property
    def tax_amount(self) -> Decimal:
        return self.subtotal * self.tax_rate

    @property
    def total(self) -> Decimal:
        return self.subtotal + self.tax_amount


@dataclass
class Invoice:
    """請求書 / Invoice."""

    invoice_number: str
    issue_date: date
    due_date: date
    seller_name: str
    seller_address: str
    seller_registration_number: str
    buyer_name: str
    buyer_address: str
    items: list[InvoiceItem] = field(default_factory=list)
    notes: str = ""

    @property
    def subtotal(self) -> Decimal:
        return sum(item.subtotal for item in self.items)

    @property
    def tax_amount(self) -> Decimal:
        return sum(item.tax_amount for item in self.items)

    @property
    def total(self) -> Decimal:
        return self.subtotal + self.tax_amount


@dataclass
class JournalEntryLine:
    """仕訳行 / Journal entry line."""

    account_code: str
    account_name: str
    debit: Decimal = Decimal("0")
    credit: Decimal = Decimal("0")
    description: str = ""


@dataclass
class JournalEntry:
    """仕訳帳エントリ / Journal entry."""

    entry_number: str
    entry_date: date
    description: str
    lines: list[JournalEntryLine] = field(default_factory=list)

    @property
    def total_debit(self) -> Decimal:
        return sum(line.debit for line in self.lines)

    @property
    def total_credit(self) -> Decimal:
        return sum(line.credit for line in self.lines)

    @property
    def is_balanced(self) -> bool:
        return self.total_debit == self.total_credit


@dataclass
class TaxItem:
    """税務項目 / Tax item."""

    description: str
    amount: Decimal
    deductible: bool = False


@dataclass
class TaxReport:
    """税務申告書 / Tax report."""

    report_type: str
    fiscal_year: int
    taxpayer_name: str
    taxpayer_id: str
    taxpayer_address: str
    items: list[TaxItem] = field(default_factory=list)
    notes: str = ""

    @property
    def gross_income(self) -> Decimal:
        return sum(item.amount for item in self.items if not item.deductible)

    @property
    def total_deductions(self) -> Decimal:
        return sum(item.amount for item in self.items if item.deductible)

    @property
    def taxable_income(self) -> Decimal:
        return self.gross_income - self.total_deductions


@dataclass
class BalanceSheetItem:
    """貸借対照表項目 / Balance sheet item."""

    account_name: str
    amount: Decimal
    category: str  # "asset", "liability", "equity"


@dataclass
class FinancialStatement:
    """決算書 / Financial statement."""

    company_name: str
    fiscal_year_start: date
    fiscal_year_end: date
    items: list[BalanceSheetItem] = field(default_factory=list)

    @property
    def total_assets(self) -> Decimal:
        return sum(item.amount for item in self.items if item.category == "asset")

    @property
    def total_liabilities(self) -> Decimal:
        return sum(item.amount for item in self.items if item.category == "liability")

    @property
    def total_equity(self) -> Decimal:
        return sum(item.amount for item in self.items if item.category == "equity")
