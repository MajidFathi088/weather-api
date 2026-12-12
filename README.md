# Historical Weather REST API

A lightweight **Flask** and **Pandas** REST API that serves historical daily temperature records from weather station datasets, alongside a web homepage listing available stations.

## Endpoints
- `GET /` — Renders the HTML homepage with the table of weather station IDs and names
- `GET /api/v1/<station>/<date>` — Returns the temperature (°C) for a specific station and date
- `GET /api/v1/<station>` — Returns all historical temperature records for a station as JSON
- `GET /api/v1/yearly/<station>/<year>` — Returns all records for a given station filtered by year

## Tech Stack
- Python
- Flask
- Pandas

## Setup & Usage
1. Extract `data_small.zip` into a `data_small/` folder in the project root.
2. Install dependencies:
   ```bash
   pip install flask pandas
   ```
3. Start the Flask server:
   ```bash
   python main.py
   ```
4. Open `http://127.0.0.1:5000` to view station IDs, then query endpoints such as `/api/v1/10/1988-10-25`.
