"""会計・税務ドキュメント生成エンジン / Document generation engine for accounting & tax."""

from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from .models import FinancialStatement, Invoice, JournalEntry, TaxReport

TEMPLATES_DIR = Path(__file__).parent.parent.parent / "templates"


class DocumentGenerator:
    """Jinja2テンプレートを使用してドキュメントを生成する / Generates documents using Jinja2 templates."""

    def __init__(self, templates_dir: Path = TEMPLATES_DIR) -> None:
        self.env = Environment(
            loader=FileSystemLoader(str(templates_dir)),
            autoescape=False,
            keep_trailing_newline=True,
        )

    def generate_invoice(self, invoice: Invoice) -> str:
        """請求書を生成する / Generate an invoice document."""
        template = self.env.get_template("invoice.md.j2")
        return template.render(invoice=invoice)

    def generate_journal_entry(self, entry: JournalEntry) -> str:
        """仕訳帳エントリを生成する / Generate a journal entry document."""
        template = self.env.get_template("journal_entry.md.j2")
        return template.render(entry=entry)

    def generate_tax_report(self, report: TaxReport) -> str:
        """税務申告書を生成する / Generate a tax report document."""
        template = self.env.get_template("tax_report.md.j2")
        return template.render(report=report)

    def generate_financial_statement(self, statement: FinancialStatement) -> str:
        """決算書を生成する / Generate a financial statement document."""
        template = self.env.get_template("financial_statement.md.j2")
        return template.render(statement=statement)

    def save(self, content: str, output_path: Path) -> None:
        """生成したドキュメントをファイルに保存する / Save generated document to a file."""
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(content, encoding="utf-8")
