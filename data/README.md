# Northstar data

Keep original files here as read-only learning inputs. The project expects
three logical sources: sales transactions, a product dimension, and a customer
dimension. Exact filenames and columns will be recorded after profiling the
actual files in the source-inspection session.

Suggested layout after that session:

- raw/: original CSV inputs; do not overwrite them.
- processed/: validated and cleaned tables created by later assignments.
- database/: optional local SQLite database created during the SQL sessions.

If no suitable data is available, use a clearly labeled synthetic dataset.
Document how it was created, what each row represents, and any artificial
values or limitations. Avoid storing real personal or sensitive information
unless the project has an explicit approved use for it.

No input data is included in this scaffold.