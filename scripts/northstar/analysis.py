"""Contracts for business summaries, time trends, and customer analysis.

Functions in this module consume clean, feature-enriched tables. They return
summary tables with stable column names so reporting can use them consistently.
"""


def calculate_sales_kpis(sales: "DataFrame") -> "DataFrame":
    """Declare overall revenue, order, customer, and profit indicators.

    Parameters
    ----------
    sales:
        Analysis-ready transaction rows containing agreed revenue, profit,
        order, customer, and date fields.

    Returns
    -------
    DataFrame
        A small, labeled KPI table with a documented time window and units.
        Counts and monetary totals must have unambiguous definitions.

    Connection
    ----------
    This provides the headline values used in the final written summary and
    dashboard-style charts.
    """
    ...


def summarize_by_dimension(
    sales: "DataFrame",
    *,
    group_columns: "tuple[str, ...]",
    metric_columns: "tuple[str, ...]",
) -> "DataFrame":
    """Aggregate selected measures by one or more business dimensions.

    Parameters
    ----------
    sales:
        Transaction-level rows with features already calculated.
    group_columns:
        Existing dimensions such as region, category, or sales channel.
    metric_columns:
        Numeric fields to summarize, with documented aggregation rules.

    Returns
    -------
    DataFrame
        One row per observed dimension combination with stable labels and
        explicitly defined totals, counts, or averages.

    Raises
    ------
    KeyError, ValueError
        If a requested dimension or metric is absent or unsuitable.

    Connection
    ----------
    This reusable contract supports category, region, channel, and product
    summaries without duplicating separate aggregation implementations.
    """
    ...


def rank_products(
    product_summary: "DataFrame", *, metric: str, limit: int = 10
) -> "DataFrame":
    """Declare a stable best-to-worst ranking for a chosen product measure.

    Parameters
    ----------
    product_summary:
        Product-level summary with a unique product key and the selected
        metric.
    metric:
        Existing numeric column used to order the products, such as revenue
        or gross profit.
    limit:
        Maximum number of ranked rows to return; the final implementation
        should define tie behavior and reject nonpositive limits.

    Returns
    -------
    DataFrame
        A ranking with the product key, useful descriptive fields, metric,
        and a one-based rank column.

    Connection
    ----------
    Reporting uses this for top and bottom product tables.
    """
    ...


def calculate_monthly_trends(sales: "DataFrame") -> "DataFrame":
    """Summarize business measures by calendar month in chronological order.

    Parameters
    ----------
    sales:
        Clean transactions with a parsed order date and agreed measures.

    Returns
    -------
    DataFrame
        One row per month, including the month key and documented revenue,
        profit, order, and customer measures.

    Notes
    -----
    The eventual implementation should make missing calendar periods and
    partial first or last months visible in the reporting contract.

    Connection
    ----------
    This feeds rolling-trend calculations and monthly charts.
    """
    ...


def build_cohort_table(sales: "DataFrame") -> "DataFrame":
    """Declare customer retention analysis by first-purchase month.

    Parameters
    ----------
    sales:
        Transaction rows with customer identifiers and parsed order dates.

    Returns
    -------
    DataFrame
        A documented cohort output with cohort month, elapsed period, active
        customers, and retention rate, subject to privacy-safe aggregation.

    Connection
    ----------
    This is an advanced pandas grouping and reshaping exercise. It uses the
    customer and date fields validated and cleaned in earlier stages.
    """
    ...
    

def calculate_rolling_metrics(
    monthly_summary: "DataFrame",
    *,
    date_column: str,
    metric_column: str,
    window: int,
    group_columns: "Sequence[str]" = (),
) -> "DataFrame":
    """Declare chronological rolling summaries over monthly measures.

    Parameters
    ----------
    monthly_summary:
        Aggregated table with one row per reporting month and optional group.
    date_column:
        Column that identifies the month and determines chronological order.
    metric_column:
        Numeric measure to summarize over the moving window.
    window:
        Positive number of periods in each rolling calculation. The lesson
        must define whether incomplete leading windows are retained.
    group_columns:
        Optional dimensions that receive independent rolling calculations.

    Returns
    -------
    DataFrame
        A derived, chronologically ordered table with the requested rolling
        measure and the original grouping context.

    Raises
    ------
    KeyError, ValueError
        If requested columns are absent, the window is not positive, or period
        ordering cannot be established.

    Connection
    ----------
    Use after monthly trend aggregation. Keep the original monthly totals so
    smooth trends can be compared with the underlying period values.
    """
    ...


def calculate_customer_metrics(
    sales: "DataFrame",
    *,
    customer_key: str,
    order_key: str,
    order_date_column: str,
    revenue_column: str,
) -> "DataFrame":
    """Declare privacy-conscious transaction metrics for each customer.

    Parameters
    ----------
    sales:
        Clean transaction-level table with validated customer and order keys.
    customer_key:
        Field used to group transactions by customer.
    order_key:
        Transaction or order identifier whose distinct count defines purchase
        frequency under the documented source grain.
    order_date_column:
        Date field used to find a customer's first and most recent purchase.
    revenue_column:
        Audited monetary field used to summarize customer sales.

    Returns
    -------
    DataFrame
        One aggregate row per customer with approved measures such as order
        count, first and latest purchase dates, and revenue total. Exclude raw
        contact details and other unnecessary identifiers.

    Raises
    ------
    KeyError, ValueError
        If required fields are absent or transaction dates cannot be compared.

    Connection
    ----------
    These aggregates feed cohort and repeat-purchase reporting. Keep the result
    at customer-metric grain and avoid including row-level sale details.
    """
    ...


def calculate_repeat_purchase_rates(
    customer_metrics: "DataFrame",
    *,
    order_count_column: str,
    customer_key: str,
) -> "DataFrame":
    """Declare aggregate repeat-purchase rates from customer-level metrics.

    Parameters
    ----------
    customer_metrics:
        Output of calculate_customer_metrics or a table with the same documented
        one-row-per-customer grain.
    order_count_column:
        Count of distinct purchases used to distinguish repeat customers.
    customer_key:
        Customer identifier used only to define the aggregate denominator; the
        final report should not expose individual customer keys.

    Returns
    -------
    DataFrame
        A small aggregate table with clearly defined total and repeat-customer
        counts and the resulting rate. State how single-purchase customers and
        missing keys are handled in the future implementation.

    Raises
    ------
    KeyError, ValueError
        If required fields are absent or the aggregate denominator is invalid.

    Connection
    ----------
    Use after per-customer metrics. Compare its population and date range with
    the cohort table before writing summary findings.
    """
    ...
