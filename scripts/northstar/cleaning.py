"""Contracts for cleaning raw Northstar tables without hiding data loss.

Cleaning policy is decided after profiling and validation. These declarations
describe outputs and safeguards; the placeholder bodies contain no logic.
"""


def normalize_category_labels(
    dataframe: "DataFrame", *, column_name: str
) -> "DataFrame":
    """Standardize spelling and whitespace for one categorical column.

    Parameters
    ----------
    dataframe:
        Input table. The completed implementation should preserve the original
        table and return a cleaned copy or a clearly documented new table.
    column_name:
        Existing category column to normalize, such as product category or
        sales region.

    Returns
    -------
    DataFrame
        A table with consistent category labels and the same row identity.

    Raises
    ------
    KeyError
        If column_name is absent.
    ValueError
        If the selected column cannot be treated as categorical text.

    Connection
    ----------
    Use after schema validation and before groupby summaries so spelling
    variants do not split one business category into multiple groups.
    """
    ...


def clean_sales_records(sales: "DataFrame") -> "DataFrame":
    """Apply the approved row-level cleaning policy to the sales fact table.

    The policy will be chosen from the observed data. It should state how
    missing identifiers, nonpositive quantities, invalid prices, and exact
    duplicate transactions are treated. It must never discard rows silently.

    Parameters
    ----------
    sales:
        Validated source sales table.

    Returns
    -------
    DataFrame
        Cleaned transaction rows with documented columns and stable keys.

    Connection
    ----------
    The cleaned table is an input to feature engineering and the product and
    customer joins. Keep a separate quality summary for any changed rows.
    """
    ...


def clean_product_records(products: "DataFrame") -> "DataFrame":
    """Standardize product attributes and enforce one row per product key.

    Parameters
    ----------
    products:
        Validated product dimension with product identifiers and descriptive
        attributes, including cost and category fields when present.

    Returns
    -------
    DataFrame
        A normalized product table suitable for a many-to-one sales join.

    Raises
    ------
    ValueError
        If duplicate or missing product identifiers prevent an unambiguous
        product dimension.

    Connection
    ----------
    This table supplies unit cost and product labels to features.py and
    analysis.py.
    """
    ...


def clean_customer_records(customers: "DataFrame") -> "DataFrame":
    """Standardize customer attributes while retaining the customer key.

    Parameters
    ----------
    customers:
        Validated customer dimension. Personally identifying fields should be
        minimized in exported summaries.

    Returns
    -------
    DataFrame
        A customer table with consistent identifiers and category values.

    Raises
    ------
    ValueError
        If customer keys cannot uniquely identify dimension records.

    Connection
    ----------
    The cleaned dimension supports customer joins and later retention and
    cohort summaries.
    """
    ...
    

def remove_duplicate_transactions(
    sales: "DataFrame",
    *,
    transaction_key: "Sequence[str]",
    keep_policy: "str" = "first",
) -> "tuple[DataFrame, dict[str, object]]":
    """Declare an auditable duplicate policy for transaction records.

    Parameters
    ----------
    sales:
        Typed sales rows produced by the preceding cleaning stage. Preserve
        this input unchanged and return a separate cleaned result.
    transaction_key:
        Field names that together define a duplicate transaction at the
        source's documented row grain. Do not assume order identifiers alone
        are unique when one order can contain several product lines.
    keep_policy:
        Explicit retention rule selected after inspecting the source, such as
        first, last, or a documented conflict-resolution policy.

    Returns
    -------
    tuple[DataFrame, dict[str, object]]
        The de-duplicated sales table and a concise quality summary containing
        counts and policy details, without exposing raw customer data.

    Raises
    ------
    ValueError
        If the key fields are missing or the requested retention policy is not
        documented for this source.

    Connection
    ----------
    Use after date and numeric typing, before joining dimensions or calculating
    revenue. The assignment must reconcile input rows, retained rows, and rows
    affected by the chosen duplicate policy.
    """
    ...
