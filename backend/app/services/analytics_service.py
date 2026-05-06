from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pandas as pd


_DATAFRAME: pd.DataFrame | None = None
_DATASET_PATH: Path | None = None
_DEFAULT_DATASET_PATH = Path(__file__).resolve().parents[2] / "data" / "retail_sales_dataset.csv"


def load_dataset(path: Path) -> pd.DataFrame:
    global _DATAFRAME, _DATASET_PATH
    df = pd.read_csv(path)
    _DATAFRAME = df
    _DATASET_PATH = path
    return df


def get_dataset() -> pd.DataFrame:
    if _DATAFRAME is None:
        if _DEFAULT_DATASET_PATH.exists():
            return load_dataset(_DEFAULT_DATASET_PATH)
        raise ValueError("No dataset loaded. Upload a CSV first.")
    return _DATAFRAME


def dataset_info() -> dict[str, Any]:
    df = get_dataset()
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "dataset_path": str(_DATASET_PATH) if _DATASET_PATH else None,
        "columns_list": list(df.columns),
    }


def build_overview() -> dict[str, Any]:
    df = get_dataset()
    total_revenue = float(df["Total Amount"].sum())
    category_revenue = (
        df.groupby("Product Category")["Total Amount"]
        .sum()
        .sort_values(ascending=False)
        .to_dict()
    )
    monthly_revenue = (
        df.assign(Month=pd.to_datetime(df["Date"]).dt.to_period("M").astype(str))
        .groupby("Month")["Total Amount"]
        .sum()
        .sort_index()
        .to_dict()
    )
    return {
        "total_revenue": total_revenue,
        "category_revenue": category_revenue,
        "monthly_revenue": monthly_revenue,
    }


def _monthly_series(df: pd.DataFrame) -> pd.Series:
    return (
        df.assign(Month=pd.to_datetime(df["Date"], errors="coerce").dt.to_period("M").astype(str))
        .groupby("Month")["Total Amount"]
        .sum()
        .sort_index()
    )


def _category_series(df: pd.DataFrame) -> pd.Series:
    return df.groupby("Product Category")["Total Amount"].sum().sort_values(ascending=False)


def _top_customers(df: pd.DataFrame, limit: int = 5) -> pd.Series:
    return df.groupby("Customer ID")["Total Amount"].sum().sort_values(ascending=False).head(limit)


def _lookup_transaction(df: pd.DataFrame, transaction_id: str) -> pd.Series | None:
    matches = df[df["Transaction ID"].astype(str) == str(transaction_id)]
    if matches.empty:
        return None
    return matches.iloc[0]


def _extract_transaction_id(query: str) -> str | None:
    match = re.search(r"transaction\s*(?:id\s*)?(\d+)", query, re.IGNORECASE)
    if match:
        return match.group(1)
    return None


def is_analytics_query(query: str) -> bool:
    text = query.lower()
    analytics_keywords = [
        "total",
        "revenue",
        "sales",
        "sum",
        "average",
        "avg",
        "mean",
        "top",
        "highest",
        "lowest",
        "trend",
        "distribution",
        "count",
        "group",
        "category",
        "month",
        "year",
        "customers",
        "age",
        "gender",
        "profit",
        "quantity",
        "lookup",
        "show",
        "detail",
        "breakdown",
    ]
    return any(keyword in text for keyword in analytics_keywords)


def answer_analytics_query(query: str) -> str:
    df = get_dataset()
    q = query.lower().strip()

    transaction_id = _extract_transaction_id(q)
    if transaction_id:
        row = _lookup_transaction(df, transaction_id)
        if row is not None:
            return (
                f"Transaction {transaction_id}: customer {row['Customer ID']}, "
                f"date {row['Date']}, category {row['Product Category']}, "
                f"quantity {row['Quantity']}, price {row['Price per Unit']}, "
                f"total amount {row['Total Amount']}."
            )
        return f"Transaction {transaction_id} was not found in the uploaded dataset."

    if any(term in q for term in ["total revenue", "total sales", "revenue", "overall sales"]):
        total = float(df["Total Amount"].sum())
        return f"Total revenue is {total:,.2f}."

    if any(term in q for term in ["top product", "top products", "product category", "category", "best category"]):
        top_categories = _category_series(df)
        top_name = top_categories.index[0]
        top_value = float(top_categories.iloc[0])
        return f"Top product category is {top_name} with revenue {top_value:,.2f}."

    if any(term in q for term in ["top customer", "top customers", "best customer", "customers"]):
        top_customers = _top_customers(df, limit=5)
        formatted = ", ".join(f"{idx}: {float(val):,.2f}" for idx, val in top_customers.items())
        return f"Top customers by total spend are {formatted}."

    if any(term in q for term in ["sales by category", "category sales", "compare categories"]):
        cat_sales = _category_series(df)
        formatted = ", ".join(f"{idx}: {float(val):,.2f}" for idx, val in cat_sales.items())
        return f"Sales by category are {formatted}."

    if any(term in q for term in ["average", "avg", "mean", "mean amount"]):
        avg_amount = float(df["Total Amount"].mean())
        return f"Average transaction amount is {avg_amount:,.2f}."

    if any(term in q for term in ["gender split", "gender", "age distribution", "age"]):
        gender_counts = df["Gender"].value_counts().to_dict()
        avg_age = float(df["Age"].mean())
        age_min = int(df["Age"].min())
        age_max = int(df["Age"].max())
        return (
            f"Gender split: {gender_counts}. Average customer age is {avg_age:.1f}, "
            f"with age range {age_min} to {age_max}."
        )

    if any(term in q for term in ["month", "trend", "monthly", "seasonality"]):
        monthly = _monthly_series(df)
        first_month = monthly.index[0]
        last_month = monthly.index[-1]
        return (
            f"Monthly trend is available from {first_month} to {last_month}. "
            f"Highest month: {monthly.idxmax()} ({float(monthly.max()):,.2f})."
        )

    if any(term in q for term in ["highest month", "best month", "peak month"]):
        monthly = _monthly_series(df)
        return f"Highest revenue month is {monthly.idxmax()} with {float(monthly.max()):,.2f}."

    if any(term in q for term in ["lowest month", "worst month", "minimum month"]):
        monthly = _monthly_series(df)
        return f"Lowest revenue month is {monthly.idxmin()} with {float(monthly.min()):,.2f}."

    if any(term in q for term in ["largest transaction", "highest transaction", "max transaction"]):
        row = df.loc[df["Total Amount"].idxmax()]
        return (
            f"Largest transaction is {row['Transaction ID']} for customer {row['Customer ID']} "
            f"in {row['Product Category']} with total amount {float(row['Total Amount']):,.2f}."
        )

    if any(term in q for term in ["count", "how many", "rows"]):
        return f"The dataset contains {df.shape[0]} rows and {df.shape[1]} columns."

    overview = build_overview()
    top_category = next(iter(overview["category_revenue"].items()))
    return (
        f"Total revenue is {overview['total_revenue']:,.2f}. "
        f"Top category is {top_category[0]} with {float(top_category[1]):,.2f}."
    )
