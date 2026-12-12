# Zürich Airbnb price prediction

The first step loads the raw Zürich Airbnb listing snapshot and checks that the expected columns are present. Listing IDs, host IDs and advertised prices are read as text.

## Quickstart instructions

Get the Inside Airbnb Zürich listing snapshot dated 25 September 2026 and save the uncompressed listings CSV as **data/ZRH_listings.csv**. [Inside Airbnb data catalogue](https://insideairbnb.com/get-the-data/)

Run these commands from the repository root.

    pixi install --locked
    pixi run --locked setup
    pixi run --locked python -c "from zurich_airbnb.data import load_data; print(load_data().shape)"

## Audit prices

The audit parses advertised prices in CHF and flags blank, unreadable, zero or negative prices. It keeps one audit row for every listing.

    pixi run --locked python -c "from zurich_airbnb.data import audit_prices, load_data; print(audit_prices(load_data()).price_status.value_counts())"

## Clean the listings

Keep listings with usable prices after checking that the audit matches the listing rows, the IDs are present and the listing IDs are unique. The cleaning log shows the listing and host counts before and after filtering.

    pixi run --locked python -c "from zurich_airbnb.data import audit_prices, load_data, prepare_listings; raw = load_data(); _, log = prepare_listings(raw, audit_prices(raw)); print(log)"

## Check neighbourhood boundaries

Download the neighbourhood GeoJSON from the same Inside Airbnb snapshot as the listings and save it as **data/neighbourhoods.geojson**. The check lists neighbourhood names that have no matching boundary. An empty list means every recorded name matched.

    pixi run --locked python -c "from zurich_airbnb.data import load_data, unmatched_neighbourhoods; print(unmatched_neighbourhoods(load_data()))"

## Save the prepared data and test split

Run this from the repository root after placing the raw listings CSV in the data folder.

    pixi run --locked prepare

The command writes **data/prepared_v1.parquet** and **data/split_v1.parquet**. Join them on listing and host IDs. The split uses seed 1209 and keeps each host together while targeting 15% of listings for the test set.
