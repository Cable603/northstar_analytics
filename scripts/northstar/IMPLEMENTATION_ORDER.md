# Implementation Order and Session Assignments

Work through one session at a time. In each lesson, first implement the named
function with guidance, then trace how its input and output connect to the next
stage. The assignment adds a small, reviewable part of the same project.

## Northstar project target

Create a repeatable analysis of sales, products, and customers that produces
validated and cleaned tables, transaction profit metrics, business summaries,
monthly and customer analysis, a local SQLite data store, and report tables,
figures, and a Markdown summary.

Exact input filenames, column names, and cleaning rules are set after source
inspection. If no approved dataset is available, choose or prepare a clearly
identified synthetic dataset before the ingestion assignments.

## Sessions

| Session | Lesson focus and first functions | Assignment deliverable |
| --- | --- | --- |
| 1 | Paths, package layout, and `discover_input_files` | Map the agreed sales, products, and customers files; record what each source represents. |
| 2 | CSV reading and profiling: `read_csv_table`, `inspect_dataframe`, `load_file_sources` | Produce a source inventory with table shape, columns, dtypes, missingness, and duplicate clues. |
| 3 | Schema and key checks: `validate_required_columns`, `validate_sales_schema`, `validate_dimension_keys` | Document required fields and report invalid or unmatched keys for all three tables. |
| 4 | Category and record cleaning: `normalize_category_labels`, `clean_sales_records`, `clean_product_records`, `clean_customer_records` | Define policies from observed data and save cleaned tables with change counts. |
| 5 | Date and numeric preparation: extend cleaning contracts; `remove_duplicate_transactions` | Produce typed, de-duplicated tables and summarize records affected by each policy. |
| 6 | Relational joins: add `join_sales_to_products`, `join_sales_to_customers`, `build_analysis_table` | Build a transaction analysis table and reconcile row counts and unmatched records. |
| 7 | Vectorized revenue and cost: `calculate_line_revenue`, `calculate_line_cost` | Add auditable transaction-level revenue and cost columns. |
| 8 | NumPy profit and safe ratios: `calculate_profit_metrics`, `calculate_safe_ratios`, `flag_suspicious_values` | Calculate gross profit and margin; document behavior for zero revenue, missing costs, and unusual values. |
| 9 | Grouped business analysis: `calculate_sales_kpis`, `summarize_by_dimension`, `rank_products` | Compare sales and profit by product, category, and available business dimensions. |
| 10 | Calendar analysis: `add_calendar_features`, `calculate_monthly_trends`, `calculate_rolling_metrics` | Produce chronological monthly performance and rolling trend tables. |
| 11 | Customer analysis: `calculate_customer_metrics`, `build_cohort_table`, `calculate_repeat_purchase_rates` | Report repeat purchasing and cohort retention using privacy-safe aggregates. |
| 12 | Reporting: `create_sales_figures`, `create_profitability_figures`, `export_analysis_tables`, `write_summary_report` | Save report-ready tables, charts, and a short business summary under outputs/. |
| 13 | SQLite and SQLAlchemy: `create_database_engine`, `create_project_schema`, `load_clean_tables` | Store the cleaned data in a local database with documented keys and table structure. |
| 14 | SQL analysis: `read_analysis_query`, `write_analysis_table` | Recreate selected pandas summaries in SQL and compare their definitions and results. |
| 15 | Reliable scripts: add logging and argument-parsing declarations to the entrypoints | Define clear command options and error messages for missing inputs and failed outputs. |
| 16 | Integration: `run_file_pipeline`, `run_database_pipeline`, then script `main` functions | Complete a documented end-to-end run and review every output and its source stage. |

## Function connection map

1. `source.py` identifies and reads inputs. Its output is the raw table mapping.
2. `validation.py` checks that each table can support the next operation.
3. `cleaning.py` standardizes and repairs records under explicit policies.
4. Join contracts combine transaction rows with product and customer details.
5. `features.py` adds revenue, cost, profit, margin, and calendar fields.
6. `analysis.py` consumes those fields to build KPI, group, trend, ranking, and
   cohort tables.
7. `database.py` stores clean tables and exposes read-only, parameterized query
   results for comparison with pandas.
8. `reporting.py` turns finished summaries into saved tables, figures, and a
   Markdown explanation.
9. `pipeline.py` coordinates the ordered stages only after their functions
   have been implemented individually.
10. Files in `scripts/` become thin command-line entrypoints after the pipeline
    contracts are implemented.

## Working rhythm and estimated effort

- Guided explanation and coding: about 60–90 minutes per session.
- Assignment work: usually 60–120 minutes; the capstone may take 3–5 hours.
- Expected project total: about 40–60 focused hours, with roughly 45 hours as
  a planning midpoint.
- At two lessons per week, allow around 8–12 weeks including assignment work.

## Completion criteria

- Raw inputs stay unchanged, and transformations have documented policies.
- Every output column has a clear meaning, type, and unit.
- Profit and margin measures handle missing costs and zero revenue explicitly.
- SQL and pandas summaries use comparable definitions.
- A new run can be followed from its script entrypoint through the saved
  tables, figures, and report.

All current function bodies are intentionally placeholders. Do not treat the
starter files as runnable code. Implement and connect them only as each lesson
reaches that stage.