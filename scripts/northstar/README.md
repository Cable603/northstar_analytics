# Northstar Outfitters Analytics

Northstar is a step-by-step Python project for learning intermediate data
analysis. The finished project will turn sales, product, and customer records
into validated, cleaned, joined, and analyzed datasets, then save tables,
charts, and a concise business summary.

## Learning rules

- Work in Python files from VS Code; do not use notebooks for this project.
- Implement one named function per lesson, in the order in
  IMPLEMENTATION_ORDER.md.
- Keep raw data unchanged. Save curated and report outputs in separate folders.
- At the end of each lesson, complete the assignment that extends the project.
- Every current function body is a docstring and an ellipsis placeholder.
  Nothing in this starter scaffold is a working analysis implementation.
- Do not add function calls or a runnable main guard until the integration
  lessons explicitly connect the stages.

## Project flow

```text
data/raw/
    -> source inspection and schema validation
    -> cleaning and key checks
    -> joined analysis table and pandas/NumPy features
    -> business summaries and database comparison
    -> outputs/tables/, outputs/figures/, and a Markdown summary
```

## Workspace map

- data/: project inputs and later curated data. Keep original input files
  separate from generated outputs.
- outputs/: report-ready tables, figures, and the final written summary.
- scripts/northstar/: reusable function contracts grouped by project stage.
- scripts/: thin command-line entrypoint declarations.
- scripts/northstar/contracts.py: project map, data flow, and scaffold rules.
- scripts/northstar/IMPLEMENTATION_ORDER.md: session sequence and assignment
  deliverables.

## Planned package modules

- source.py: file discovery, CSV reading, and source profiling.
- validation.py: required fields, sales schema, and dimension-key checks.
- cleaning.py: category normalization and explicit table-cleaning policies.
- features.py: date fields, line revenue, line cost, profit, and margin.
- analysis.py: business KPIs, dimension summaries, product rankings, monthly
  trends, and customer cohorts.
- database.py: SQLAlchemy connection, schema, table loading, and query contracts.
- reporting.py: report figures, CSV exports, and the Markdown summary.
- pipeline.py: future file-based and database-backed stage orchestration.

## Source data expectations

The initial design assumes sales transactions, a product dimension, and a
customer dimension. The exact filenames, column names, key constraints, and
cleaning policies will be finalized after the source-inspection lesson. If no
real data is available, the project can use a clearly documented synthetic
dataset prepared as a separate learning exercise.

## Planned tools

Python 3, pandas, NumPy, Matplotlib, Seaborn, and SQLAlchemy with SQLite.
Dependencies are listed in requirements.txt. Database credentials or other
secrets must not be stored in this repository.

## Current status

This is a declaration-only learning scaffold. Follow the implementation order
one function at a time; the scripts are intentionally not runnable yet.