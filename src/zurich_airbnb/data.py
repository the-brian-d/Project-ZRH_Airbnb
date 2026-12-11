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
