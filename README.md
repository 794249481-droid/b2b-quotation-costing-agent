# B2B Quotation & Costing Agent

> Generate transparent, repeatable quotations from a product specification and an explicit pricing configuration.

一个本地运行的 B2B 报价与成本核算 Agent。它把产品配置、数量、包装、运输和税费拆开计算，输出客户版报价和内部核算结果。项目不包含任何真实公司价格。

## Features

- explicit, auditable line-item calculations
- configurable currency, tax, packaging and freight
- customer quotation and internal costing output
- CSV export for later spreadsheet work
- no network calls and no hidden price defaults

## Quick start

```bash
python -m quotation_agent examples/sample_quote.json --output quote.md
```

Use `--format csv` for a spreadsheet-friendly export.

The input has two parts: `items` and `charges`. A charge can be a fixed amount or a percentage of the item subtotal.

## Important limitation

This is a calculation assistant, not a source of truth for freight, tax, certification or contractual terms. Replace every `NEEDS_CONFIRMATION` value with an approved business parameter before sending a quotation.

## License

MIT. See [LICENSE](LICENSE).

中文说明见 [README.zh-CN.md](README.zh-CN.md)。

