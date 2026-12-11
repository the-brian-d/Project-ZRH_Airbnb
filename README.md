# Zürich Airbnb price prediction

The first step loads the raw Zürich Airbnb listing snapshot and checks that the expected columns are present. Listing IDs, host IDs and advertised prices are read as text.

## Marker’s Quickstart

Get the Inside Airbnb Zürich listing snapshot dated 25 September 2026 and save the uncompressed listings CSV as **data/ZRH_listings.csv**. [Inside Airbnb data catalogue](https://insideairbnb.com/get-the-data/)

Run these commands from the repository root.

    pixi install --locked
    pixi run --locked setup
    pixi run --locked python -c "from zurich_airbnb.data import load_data; print(load_data().shape)"

## Audit prices

The audit parses advertised prices in CHF and flags blank, unreadable, zero or negative prices. It keeps one audit row for every listing.

    pixi run --locked python -c "from zurich_airbnb.data import audit_prices, load_data; print(audit_prices(load_data()).price_status.value_counts())"
