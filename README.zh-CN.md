# B2B 报价与成本核算 Agent

把产品规格、数量、包装、运费和税费拆开计算，生成可复核的报价结果。

## 使用

```bash
python -m quotation_agent examples/sample_quote.json --output quote.md
```

输入文件包含 `items` 和 `charges`。项目只使用输入中明确提供的数值，不会自行猜测运费、税率或公司价格。

## 输出

- 产品明细
- 小计
- 固定费用
- 按比例费用
- 总价
- 每件平均价
- 待确认参数提醒

使用 `--format csv` 可以导出到表格软件继续处理。

公开项目或分享给客户前，请替换示例数据，并检查币种、税费、运输条款和报价有效期。

