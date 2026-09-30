"""Contracts for generating readable, reproducible project outputs.

Reporting functions receive finished summary tables. They should make chart
labels and units clear and save derived outputs without changing input tables.
"""


def create_sales_figures(
    monthly_summary: "DataFrame",
    category_summary: "DataFrame",
) -> "list[Figure]":
    """Declare the sales-trend and category-comparison figures.

    Parameters
    ----------
    monthly_summary:
        Chronological output from analysis.calculate_monthly_trends.
    category_summary:
        Grouped category measures from analysis.summarize_by_dimension.

    Returns
    -------
    list[Figure]
        Matplotlib figures with informative titles, axis labels, units, and
        legends where needed.

    Connection
    ----------
    The file pipeline supplies these summaries and the output stage saves the
    returned figures under the configured figures directory.
    """
    ...


def create_profitability_figures(
    product_summary: "DataFrame",
    category_summary: "DataFrame",
) -> "list[Figure]":
    """Declare visual comparisons of product and category profitability.

    Parameters
    ----------
    product_summary:
        Product-level revenue, cost, profit, and margin results.
    category_summary:
        Equivalent results grouped by product category.

    Returns
    -------
    list[Figure]
        Figures that distinguish currency totals from percentage margins and
        avoid misleading comparisons across different scales.

    Connection
    ----------
    This presents features produced by features.py and summaries produced by
    analysis.py.
    """
    ...


def export_analysis_tables(
    tables: "Mapping[str, DataFrame]",
    output_directory: "Path",
) -> "list[Path]":
    """Declare export of named summary DataFrames to durable files.

    Parameters
    ----------
    tables:
        Mapping from approved, stable output names to summary tables.
    output_directory:
        Destination for report-ready CSV tables; raw inputs must not be
        overwritten.

    Returns
    -------
    list[Path]
        Paths for every table written, in the same order as the requested
        output mapping.

    Raises
    ------
    OSError, ValueError
        If a destination cannot be written or a table name is not approved.

    Connection
    ----------
    The pipeline gathers the summary tables and passes them here after
    analysis is complete.
    """
    ...


def write_summary_report(
    kpis: "DataFrame",
    monthly_summary: "DataFrame",
    product_ranking: "DataFrame",
    output_path: "Path",
) -> "Path":
    """Declare creation of a concise Markdown business summary.

    Parameters
    ----------
    kpis:
        Labeled headline measures with a known reporting period.
    monthly_summary:
        Chronological performance table used to describe trend direction.
    product_ranking:
        Selected best and worst product results with documented metric names.
    output_path:
        Destination Markdown path under the project output directory.

    Returns
    -------
    Path
        Location of the saved report.

    Notes
    -----
    The report should separate observed results from interpretation and
    include definitions for revenue, gross profit, and margin.
    """
    ...