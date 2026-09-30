"""Contracts for moving Northstar data through a relational database.

The first database milestone uses a local SQLite database. Keep connection
details outside analysis functions and avoid embedding secrets in source files.
"""


def create_database_engine(database_path: "Path") -> "Engine":
    """Declare construction of the project's database connection handle.

    Parameters
    ----------
    database_path:
        Local database-file location chosen by project configuration.

    Returns
    -------
    Engine
        A reusable SQLAlchemy engine with connection lifecycle managed by the
        database layer.

    Raises
    ------
    OSError, ValueError
        If the path is unusable or the selected database URL is invalid.

    Connection
    ----------
    The file pipeline uses CSV readers. The database pipeline obtains this
    engine once and passes it to the table and query contracts below.
    """
    ...


def create_project_schema(engine: "Engine") -> None:
    """Declare the Northstar table layout and its relational key constraints.

    Parameters
    ----------
    engine:
        Database engine returned by create_database_engine.

    Returns
    -------
    None
        The operation establishes the schema in the configured database.

    Notes
    -----
    Document primary keys, foreign keys, expected column types, and the
    distinction between transaction facts and product and customer dimensions.

    Connection
    ----------
    Create the schema before loading the cleaned source tables.
    """
    ...


def load_clean_tables(
    engine: "Engine",
    tables: "Mapping[str, DataFrame]",
) -> None:
    """Declare controlled loading of validated, cleaned tables into SQL.

    Parameters
    ----------
    engine:
        Active database engine for the project.
    tables:
        Named clean DataFrames, such as sales, products, and customers.

    Returns
    -------
    None
        Table names, key policy, and transaction behavior are part of the
        loading contract.

    Raises
    ------
    ValueError, RuntimeError
        If a table violates the schema or a database transaction fails.

    Connection
    ----------
    This follows schema creation and becomes the source for SQL analysis.
    Preserve atomic behavior so partial loads are not mistaken for success.
    """
    ...


def read_analysis_query(
    engine: "Engine",
    query: str,
    parameters: "Mapping[str, object]",
) -> "DataFrame":
    """Declare execution of a read-only, parameterized analysis query.

    Parameters
    ----------
    engine:
        Active database engine.
    query:
        SQL statement maintained by the project and limited to the intended
        analysis purpose.
    parameters:
        Bound values kept separate from SQL text to avoid unsafe string
        construction.

    Returns
    -------
    DataFrame
        Query results with documented column names and data types.

    Raises
    ------
    ValueError, RuntimeError
        If query parameters are invalid or the database reports an error.

    Connection
    ----------
    Compare this result with equivalent pandas summaries in analysis.py.
    """
    ...


def write_analysis_table(
    engine: "Engine",
    dataframe: "DataFrame",
    table_name: str,
    *,
    if_exists: str,
) -> None:
    """Declare controlled persistence of a documented result table.

    Parameters
    ----------
    engine:
        Active database engine.
    dataframe:
        Summary result whose schema has been reviewed before storage.
    table_name:
        Approved output table name; it must not be formed from untrusted input.
    if_exists:
        Explicit table replacement policy selected by the caller.

    Returns
    -------
    None
        The declared output is a table in the configured database.

    Connection
    ----------
    This is used after analysis and before any downstream SQL reporting.
    """
    ...