"""Contracts for connecting the project stages into complete workflows.

These functions are integration targets for the final sessions. Their future
bodies will coordinate module functions; this scaffold deliberately contains
no calls, imports, or execution order code yet.
"""


def run_file_pipeline(
    data_directory: "Path",
    output_directory: "Path",
) -> "dict[str, object]":
    """Declare the end-to-end workflow that starts from project CSV files.

    Parameters
    ----------
    data_directory:
        Folder containing the original sales, product, and customer sources.
    output_directory:
        Destination for documented report tables, figures, and summaries.

    Returns
    -------
    dict[str, object]
        A compact run summary with source counts, quality counts, report
        locations, and the processing period.

    Raises
    ------
    FileNotFoundError, ValueError, OSError
        If an input is missing or invalid, or a requested output cannot be
        written. The eventual implementation should preserve stage context.

    Intended stage order
    --------------------
    Discover and read -> profile and validate -> clean -> join -> calculate
    features -> summarize -> create reports -> export outputs.

    Connection
    ----------
    This contract is implemented last, after each individual stage function
    has been written and reviewed.
    """
    ...


def run_database_pipeline(
    database_path: "Path",
    output_directory: "Path",
) -> "dict[str, object]":
    """Declare the workflow that analyzes and reports from relational data.

    Parameters
    ----------
    database_path:
        Local SQLite database containing the approved project tables.
    output_directory:
        Destination for the same report outputs produced by the file workflow.

    Returns
    -------
    dict[str, object]
        A compact summary of query results, comparison checks, and output
        locations.

    Intended stage order
    --------------------
    Connect -> inspect schema -> read or query inputs -> perform or compare
    analysis -> export tables and figures -> close resources cleanly.

    Connection
    ----------
    The database workflow should share reporting contracts with the file
    pipeline so the two paths produce comparable outputs.
    """
    ...