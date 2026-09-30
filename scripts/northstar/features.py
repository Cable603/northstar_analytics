"""Contracts for row-level sales and profitability feature engineering.

Use pandas and NumPy vector operations in the eventual implementations.
Keep raw inputs unchanged, define monetary rounding at report boundaries, and
document the selected discount and return policy before calculating profit.
"""


def add_calendar_features(sales: "DataFrame") -> "DataFrame":
    """Declare the date-derived fields used in trend analysis.

    Parameters
    ----------
    sales:
        Cleaned transaction table with a validated order-date column.

    Returns
    -------
    DataFrame
        A transaction table with documented year, month, and month-start
        fields added for chronological aggregation.

    Raises
    ------
    KeyError, ValueError
        If the required order date is missing or cannot be interpreted.

    Connection
    ----------
    Monthly trend functions in analysis.py use these fields after cleaning.
    """
    ...


def calculate_line_revenue(sales: "DataFrame") -> "DataFrame":
    """Declare the vectorized calculation of transaction-line revenue.

    Parameters
    ----------
    sales:
        Cleaned rows with quantity, unit selling price, and any approved
        discount or return fields.

    Returns
    -------
    DataFrame
        A new table or documented copy with a line_revenue column. The exact
        definition must state how discounts, refunds, and tax are handled.

    Connection
    ----------
    This is the first monetary feature used by sales KPIs and profit metrics.
    Prefer a pandas column expression over row-by-row Python execution.
    """
    ...


def calculate_line_cost(
    sales_with_products: "DataFrame",
) -> "DataFrame":
    """Declare cost-of-goods-sold calculation after product costs are joined.

    Parameters
    ----------
    sales_with_products:
        Sales rows enriched with the matching unit cost from products.py's
        upstream product dimension join.

    Returns
    -------
    DataFrame
        Rows with a documented line_cost field and the original transaction
        keys needed for aggregation.

    Raises
    ------
    ValueError
        If product costs are missing or invalid under the chosen policy.

    Connection
    ----------
    Feed this result and line revenue into calculate_profit_metrics.
    """
    ...


def calculate_profit_metrics(sales_with_costs: "DataFrame") -> "DataFrame":
    """Declare gross profit and margin calculations with NumPy edge handling.

    Parameters
    ----------
    sales_with_costs:
        Transaction rows with agreed revenue and cost columns.

    Returns
    -------
    DataFrame
        A new table with gross_profit and gross_margin fields. The contract
        must define the result for zero revenue and non-finite input values.

    Notes
    -----
    The future implementation should use vectorized pandas expressions and
    NumPy masking or selection instead of Python loops. Preserve enough
    precision for later aggregation; round only for display or export.

    Connection
    ----------
    These fields feed product, category, region, and monthly profit summaries
    in analysis.py.
    """
    ...
    

def calculate_safe_ratios(
    dataframe: "DataFrame",
    *,
    numerator_column: str,
    denominator_column: str,
    output_column: str,
    zero_denominator_policy: str = "missing",
) -> "DataFrame":
    """Declare vectorized ratio calculation with explicit zero handling.

    Parameters
    ----------
    dataframe:
        Feature table containing numeric numerator and denominator columns.
        Preserve the supplied table when creating the result.
    numerator_column:
        Name of the value to divide, such as profit.
    denominator_column:
        Name of the divisor, such as revenue.
    output_column:
        Name for the resulting ratio column, such as profit_margin.
    zero_denominator_policy:
        Documented choice for zero or missing denominators. Do not silently
        convert undefined ratios to zero or infinity.

    Returns
    -------
    DataFrame
        A copy or clearly identified derived table with the named ratio column.

    Raises
    ------
    KeyError, ValueError
        If the requested source columns are absent or the policy is unsupported.

    Connection
    ----------
    Use NumPy masking or selection for vectorized edge-case handling. This
    contract supports margins and other safe ratios after profit features.
    """
    ...


def flag_suspicious_values(
    dataframe: "DataFrame",
    *,
    value_columns: "Sequence[str]",
    lower_bounds: "Mapping[str, float] | None" = None,
    upper_bounds: "Mapping[str, float] | None" = None,
) -> "DataFrame":
    """Declare non-destructive flags for values that need review.

    Parameters
    ----------
    dataframe:
        Derived transaction table whose measures should be screened.
    value_columns:
        Numeric fields selected for review after their meanings and units are
        documented.
    lower_bounds, upper_bounds:
        Optional per-column thresholds chosen from domain knowledge or
        exploratory analysis. They are review criteria, not automatic filters.

    Returns
    -------
    DataFrame
        A derived table with explicit Boolean review flags or a documented
        flag summary. The original records remain available for inspection.

    Raises
    ------
    KeyError, ValueError
        If a selected field is missing, non-numeric, or paired with an invalid
        threshold definition.

    Connection
    ----------
    Run after revenue, cost, profit, and ratio features exist. Report unusual
    rows for review; do not discard or alter them automatically.
    """
    ...
