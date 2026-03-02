# agent-textwork

会計・税務ドキュメント自動生成テスト / Accounting & Tax Document Auto-Generation Test

## 概要 / Overview

このリポジトリは、会計・税務ドメインにおける自動ドキュメント生成のテストを目的としています。
Jinja2テンプレートエンジンを使用して、以下のドキュメントを生成します。

This repository is for testing automatic document generation in the accounting and tax domain.
It uses the Jinja2 template engine to generate the following documents:

- **請求書 / Invoice** — 適格請求書（インボイス）対応
- **仕訳帳 / Journal Entry** — 貸借一致チェック付き
- **税務申告書 / Tax Report** — 所得税・法人税など
- **決算書 / Financial Statement** — 貸借対照表（B/S）

## プロジェクト構成 / Project Structure

```
agent-textwork/
├── src/
│   └── document_generator/
│       ├── __init__.py       # パッケージエントリポイント
│       ├── generator.py      # ドキュメント生成エンジン
│       └── models.py         # データモデル
├── templates/                # Jinja2テンプレート
│   ├── invoice.md.j2
│   ├── journal_entry.md.j2
│   ├── tax_report.md.j2
│   └── financial_statement.md.j2
├── tests/                    # pytestテストスイート
│   ├── test_invoice.py
│   ├── test_journal_entry.py
│   ├── test_tax_report.py
│   └── test_financial_statement.py
└── pyproject.toml
```

## セットアップ / Setup

```bash
pip install jinja2
# (開発用 / for development)
pip install pytest
```

## テスト実行 / Running Tests

```bash
python -m pytest tests/ -v
```

## 使用例 / Usage Example

```python
from datetime import date
from decimal import Decimal
from src.document_generator import DocumentGenerator, Invoice
from src.document_generator.models import InvoiceItem

generator = DocumentGenerator()

invoice = Invoice(
    invoice_number="INV-2024-001",
    issue_date=date(2024, 4, 1),
    due_date=date(2024, 4, 30),
    seller_name="株式会社サンプル",
    seller_address="東京都千代田区丸の内1-1-1",
    seller_registration_number="T1234567890123",
    buyer_name="サンプル商事株式会社",
    buyer_address="大阪府大阪市北区梅田2-2-2",
    items=[
        InvoiceItem("会計コンサルティング", Decimal("10"), Decimal("50000")),
    ],
)

markdown = generator.generate_invoice(invoice)
print(markdown)
```
