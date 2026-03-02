"""仕訳帳生成テスト / Tests for journal entry document generation."""

import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from document_generator import DocumentGenerator, JournalEntry
from document_generator.models import JournalEntryLine


@pytest.fixture
def generator() -> DocumentGenerator:
    return DocumentGenerator()


@pytest.fixture
def sample_entry() -> JournalEntry:
    return JournalEntry(
        entry_number="JE-2024-001",
        entry_date=date(2024, 4, 1),
        description="事務用品購入",
        lines=[
            JournalEntryLine(
                account_code="620",
                account_name="消耗品費",
                debit=Decimal("10000"),
                credit=Decimal("0"),
                description="事務用品",
            ),
            JournalEntryLine(
                account_code="135",
                account_name="仮払消費税",
                debit=Decimal("1000"),
                credit=Decimal("0"),
                description="消費税10%",
            ),
            JournalEntryLine(
                account_code="110",
                account_name="現金",
                debit=Decimal("0"),
                credit=Decimal("11000"),
                description="支払",
            ),
        ],
    )


def test_journal_entry_generation_returns_string(generator: DocumentGenerator, sample_entry: JournalEntry) -> None:
    result = generator.generate_journal_entry(sample_entry)
    assert isinstance(result, str)
    assert len(result) > 0


def test_journal_entry_contains_entry_number(generator: DocumentGenerator, sample_entry: JournalEntry) -> None:
    result = generator.generate_journal_entry(sample_entry)
    assert "JE-2024-001" in result


def test_journal_entry_contains_description(generator: DocumentGenerator, sample_entry: JournalEntry) -> None:
    result = generator.generate_journal_entry(sample_entry)
    assert "事務用品購入" in result


def test_journal_entry_contains_accounts(generator: DocumentGenerator, sample_entry: JournalEntry) -> None:
    result = generator.generate_journal_entry(sample_entry)
    assert "消耗品費" in result
    assert "仮払消費税" in result
    assert "現金" in result


def test_journal_entry_contains_amounts(generator: DocumentGenerator, sample_entry: JournalEntry) -> None:
    result = generator.generate_journal_entry(sample_entry)
    assert "10,000" in result
    assert "1,000" in result
    assert "11,000" in result


def test_journal_entry_balanced_status(generator: DocumentGenerator, sample_entry: JournalEntry) -> None:
    result = generator.generate_journal_entry(sample_entry)
    assert "✅ 一致" in result


def test_journal_entry_is_balanced(sample_entry: JournalEntry) -> None:
    assert sample_entry.is_balanced is True
    assert sample_entry.total_debit == Decimal("11000")
    assert sample_entry.total_credit == Decimal("11000")


def test_journal_entry_unbalanced() -> None:
    entry = JournalEntry(
        entry_number="JE-ERR-001",
        entry_date=date(2024, 1, 1),
        description="不均衡仕訳",
        lines=[
            JournalEntryLine("110", "現金", debit=Decimal("5000")),
            JournalEntryLine("400", "売上", credit=Decimal("4000")),
        ],
    )
    assert entry.is_balanced is False


def test_journal_entry_unbalanced_shows_in_document(generator: DocumentGenerator) -> None:
    entry = JournalEntry(
        entry_number="JE-ERR-001",
        entry_date=date(2024, 1, 1),
        description="不均衡仕訳",
        lines=[
            JournalEntryLine("110", "現金", debit=Decimal("5000")),
            JournalEntryLine("400", "売上", credit=Decimal("4000")),
        ],
    )
    result = generator.generate_journal_entry(entry)
    assert "❌ 不一致" in result
