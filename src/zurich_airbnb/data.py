from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "id", "host_id", "price", "last_scraped", "room_type", "property_type",
    "neighbourhood_cleansed", "number_of_reviews", "latitude", "longitude",
    "accommodates", "beds", "bedrooms", "bathrooms", "bathrooms_text",
    "amenities", "review_scores_rating",
}


def load_data(path: Path | str = "data/ZRH_listings.csv") -> pd.DataFrame:
    """Load the raw listing snapshot and check the required columns."""
    # Read IDs and prices as text before validating them
    listings = pd.read_csv(path, dtype=dict.fromkeys(("id", "host_id", "price"), "string"))
    missing = REQUIRED_COLUMNS.difference(listings.columns)
    if missing:
        raise ValueError(f"Missing listing columns: {', '.join(sorted(missing))}")
    return listings


def audit_prices(listings: pd.DataFrame) -> pd.DataFrame:
    """Return each listing's numeric CHF price and an audit status."""
    raw = listings["price"].str.strip().fillna("")
    # The export uses $ for prices in CHF
    valid_format = raw.str.fullmatch(
        r"\$?[+-]?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?",
        na=False,
    )
    amount = pd.to_numeric(
        raw.where(valid_format).str.replace(r"[$,]", "", regex=True),
        errors="coerce",
    ).astype("float64")
    # Give blank prices their own status
    status = pd.Series("usable", index=listings.index, dtype="string")
    status.loc[amount.isna()] = "unparseable"
    status.loc[amount.eq(0)] = "zero"
    status.loc[amount.lt(0)] = "negative"
    status.loc[raw.eq("")] = "blank"
    return pd.DataFrame({"price_chf": amount, "price_status": status})
