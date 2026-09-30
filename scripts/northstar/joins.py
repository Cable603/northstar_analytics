"""Contracts for joining transaction facts to product and customer dimensions.

Keep joins in their own stage so key choice, cardinality, unmatched records, and
row counts can be learned and reviewed before derived metrics are calculated.
All function bodies below are lesson placeholders, not working join logic.
"""


def join_sales_to_products(
    sales: "DataFrame",
    products: "DataFrame",
    *,
    sales_product_key: str,
    product_key: str,
) -> "DataFrame":
    """Declare a many-to-one join from transaction rows to product attributes.

    Parameters
    ----------
    sales:
        Cleaned transaction table at its documented line-item grain.
    products:
        Cleaned product dimension with one approved row per product key.
    sales_product_key:
        Product identifier column in the transaction table.
    product_key:
        Corresponding unique identifier column in the product dimension.

    Returns
    -------
    DataFrame
        A derived transaction table enriched with approved product labels and
        cost fields. Preserve the sales row grain and report unmatched keys.

    Raises
    ------
    KeyError, ValueError
        If join fields are absent, product keys are ambiguous, or the selected
        join cardinality would unexpectedly duplicate transaction rows.

    Connection
    ----------
    Use after source validation and product cleaning. Its output is the input
    to the customer join and then to revenue and cost feature contracts.
    """
    ...


def join_sales_to_customers(
    sales_with_products: "DataFrame",
    customers: "DataFrame",
    *,
    sales_customer_key: str,
    customer_key: str,
) -> "DataFrame":
    """Declare a many-to-one join from transaction rows to customer attributes.

    Parameters
    ----------
    sales_with_products:
        Transaction table already enriched with product data.
    customers:
        Cleaned customer dimension with a unique row per approved customer key.
    sales_customer_key:
        Customer identifier column carried by the transaction table.
    customer_key:
        Matching identifier column in the customer dimension.

    Returns
    -------
    DataFrame
        A derived table with permitted customer attributes while retaining the
        transaction row grain. Do not add unnecessary personal details.

    Raises
    ------
    KeyError, ValueError
        If join fields are absent, customer keys are ambiguous, or join
        cardinality would unexpectedly multiply transaction rows.

    Connection
    ----------
    Use after the product join and customer cleaning. Keep only columns needed
    for documented analysis and privacy-safe summaries.
    """
    ...


def build_analysis_table(
    sales: "DataFrame",
    products: "DataFrame",
    customers: "DataFrame",
    *,
    sales_product_key: str,
    product_key: str,
    sales_customer_key: str,
    customer_key: str,
) -> "DataFrame":
    """Declare the assembled transaction table used by later analyses.

    Parameters
    ----------
    sales:
        Validated and cleaned transaction rows at the confirmed source grain.
    products:
        Validated and cleaned product dimension.
    customers:
        Validated and cleaned customer dimension.
    sales_product_key, product_key:
        Matching product identifiers passed to the product join contract.
    sales_customer_key, customer_key:
        Matching customer identifiers passed to the customer join contract.

    Returns
    -------
    DataFrame
        One analysis-ready row per retained transaction line, with explicitly
        selected product and customer fields. Include enough information in a
        quality summary to explain unmatched dimension records.

    Raises
    ------
    KeyError, ValueError
        If required keys are absent, dimensions are ambiguous, or the joined
        row count violates the documented transaction grain.

    Connection
    ----------
    This is the integration boundary between cleaning and feature engineering.
    Implement the two individual joins first, then connect them here.
    """
    ...
