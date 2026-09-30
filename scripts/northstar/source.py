"""Contracts for discovering, reading, and inspecting Northstar source data.

These declarations form the first project stage. They define how raw CSV files
become DataFrames and what source metadata the validation stage can expect.
Implement one function at a time; ellipses mark intentionally empty bodies.
"""


def discover_input_files(data_directory: "Path") -> "dict[str, Path]":
    """Describe the expected raw files and resolve their paths.

    Parameters
    ----------
    data_directory:
        Project data folder containing the sales, products, and customers
        source files. The directory is supplied by the caller so the contract
        does not depend on the process working directory.

    Returns
    -------
    dict[str, Path]
        A mapping with stable keys for sales, products, and customers. Values
        identify the corresponding input file paths.

    Raises
    ------
    FileNotFoundError
        If the directory or any required source file is absent.
    ValueError
        If multiple files could satisfy a required source name.

    Connection
    ----------
    This is the first file-based function. Its path mapping will feed
    read_csv_table and eventually the file-pipeline declaration.
    """
    ...


def read_csv_table(path: "Path", *, expected_table: "str") -> "DataFrame":
    """Declare the CSV-to-DataFrame boundary for one named source table.

    Parameters
    ----------
    path:
        Location supplied by discover_input_files; this read must leave the
        source file unchanged.
    expected_table:
        Stable source label such as sales, products, or customers, used later
        to make diagnostics understandable before schema checks are added.

    Returns
    -------
    DataFrame
        A newly read pandas table with source column labels preserved until
        validation and cleaning decide how to standardize them.

    Raises
    ------
    FileNotFoundError
        If path does not exist.
    ValueError
        If the file is empty or cannot be interpreted as a delimited table.

    Connection
    ----------
    The returned table is an input to validation.py. It is not cleaned,
    filtered, aggregated, or written back to the source location.
    """
    ...


def inspect_dataframe(
    dataframe: "DataFrame", *, table_name: "str"
) -> "dict[str, object]":
    """Describe a table's shape, columns, types, missingness, and key clues.

    Parameters
    ----------
    dataframe:
        A table loaded from one source. Inspection must be read-only.
    table_name:
        Human-readable source label included in the returned description.

    Returns
    -------
    dict[str, object]
        A concise profile containing row and column counts, column names,
        observed dtypes, missing-value counts, and duplicate-row count. Do not
        include raw customer identifiers or other sensitive row-level data.

    Connection
    ----------
    This profile supports the schema-validation session and helps the learner
    decide which constraints belong in validation.py.
    """
    ...


def load_file_sources(data_directory: "Path") -> "dict[str, DataFrame]":
    """Declare the grouped result expected from the file-source stage.

    Parameters
    ----------
    data_directory:
        Project data folder whose required input paths are resolved by the
        source-discovery contract.

    Returns
    -------
    dict[str, DataFrame]
        A mapping with stable sales, products, and customers table names.

    Raises
    ------
    FileNotFoundError, ValueError
        Source discovery or file-reading problems, with table context added
        when this orchestration contract is implemented.

    Connection
    ----------
    This is a later integration target. Implement discovery and single-table
    reading first; only then connect them here.
    """
    ...