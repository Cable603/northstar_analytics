# Source Schema Notes

Complete this document during the source-inspection and validation sessions.
Record what the files actually contain before choosing cleaning rules.

## Dataset-level notes

- Source location:
- Date inspected:
- Source provenance or synthetic-data description:
- Reporting period covered:
- Known limitations:

## Sales transactions

- File name:
- Row grain: one row represents
- Candidate transaction key:
- Order-date field and observed format:
- Product foreign key:
- Customer foreign key:
- Quantity field and unit:
- Unit-price field and currency:
- Discount, tax, refund, or return fields:
- Duplicate-key and duplicate-row findings:
- Missing-value findings:

## Products

- File name:
- Row grain: one row represents
- Product primary key:
- Descriptive fields:
- Category fields:
- Unit cost field and currency:
- Duplicate-key findings:
- Missing-value findings:

## Customers

- File name:
- Row grain: one row represents
- Customer primary key:
- Region or segment fields:
- Personal or sensitive columns to exclude from reports:
- Duplicate-key findings:
- Missing-value findings:

## Relationship checks

- Sales-to-products key:
- Sales-to-customers key:
- Unmatched sales product keys:
- Unmatched sales customer keys:
- Expected relationship cardinality:

## Cleaning decisions

| Field or issue | Observed values | Decision | Reason | Rows affected |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Approved output columns

List each analysis-table and report field with its definition, data type, and
unit. Mark which fields contain counts, currency totals, percentages, or dates.

Do not record customer-level personal details here. Keep notes aggregated and
focused on schema and data quality.