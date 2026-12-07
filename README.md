# Passive Portfolio Rebalancer

A tool to help you maintain your desired asset allocation in a passive stock portfolio. Given your current holdings and a target allocation, it calculates what to buy to rebalance — without selling.

Available as both a **web app** (Flask) and a **command-line tool**.

## Features

- **One page**: shows which core holdings are off target and by how much in dollars, with shares held, then the trades that fix it
- **Core / Satellite Split**: Rebalancing is calculated only on your "core" passive holdings; the "satellite" portfolio is tracked but not touched, with its own tab
- **Deviation over time**: its own page (History, in the header) charting how far each core holding is from target, from a daily record kept in `data/deviation_history.csv` (one point per day the page is opened)
- **FHSA, RRSP and TFSA room**: its own page (Contributions, in the header) showing how much room is left in each account and warning when you're within 10% of the limit or over it
- **Two rebalance plans**: *Buy only* (what to buy to hit your targets without selling anything) or *Buy and sell* (trade every holding straight back to target)
- **Investment Scenario** (command line): given a cash amount, shows exactly what to buy and in what order to best maintain your allocation
- **Live Prices**: Fetches current closing prices via the MarketStack API
- **Exchange Rate**: Converts USD holdings to CAD using the Bank of Canada's daily rate (free, no key; falls back to a local backup)
- **Add New Tickers**: Add new stocks to your portfolio directly from the web interface
- **Password Protected**: Simple session-based authentication for the web app

## Installation

1. **Clone the repository**
    ```bash
    git clone https://github.com/mcavoyst/passive-portfolio-flask.git
    cd passive-portfolio-flask
    ```

2. **Create and activate a virtual environment**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **API keys**

    One API key is required:
    - [MarketStack](http://api.marketstack.com) — current stock prices

    The USD→CAD rate comes from the [Bank of Canada](https://www.bankofcanada.ca/valet/docs) and needs no key.

    Create a `.env` file in the root directory:
    ```
    PRICE_API_KEY=your_marketstack_key
    FLASK_SECRET_KEY=some_long_random_string
    APP_PASSWORD=your_chosen_password
    ```

5. **Add your data**

    Place the following files in the `/data` folder (see `/example` for formatting):
    - `portfolio_data.csv` — your current holdings (ticker, exchange, quantity, currency, closing_price, update_date)
    - `model_portfolio.csv` — your target allocations by ticker (must sum to 1.00)
    - `exchange_rate.txt` — fallback exchange rate used if the API is unavailable

## Usage

### Web App (recommended)

```bash
./start.sh
```

Then open [http://localhost:8080](http://localhost:8080) and log in with your `APP_PASSWORD`.

### Self-hosting (Docker + Tailscale)

Runs in Docker on any machine, reachable privately over Tailscale, and redeploys itself when you push to GitHub.

1. **Install Docker** ([docs](https://docs.docker.com/engine/install/)) and let your user run it:
    ```bash
    sudo usermod -aG docker $USER   # log out and back in
    ```
2. **Clone and add your private files** (`.env` and `data/` are not in git):
    ```bash
    git clone https://github.com/mcavoyst/passive-portfolio-flask.git ~/passive-portfolio
    cd ~/passive-portfolio
    # copy in .env and data/portfolio_data.csv, model_portfolio.csv, exchange_rate.txt
    docker compose up -d --build
    ```
3. **Share it on your tailnet** (HTTPS, nothing exposed to the internet):
    ```bash
    sudo tailscale serve --bg 8080
    ```
    Open the `https://<server>.<tailnet>.ts.net` URL it prints on any device signed in to your tailnet.
4. **Auto-deploy** — check GitHub every 5 minutes and rebuild if `main` changed:
    ```bash
    (crontab -l 2>/dev/null; echo "*/5 * * * * $HOME/passive-portfolio/deploy/update.sh >> $HOME/passive-portfolio/logs/update.log 2>&1") | crontab -
    ```

The container restarts on reboot or crash. Your data lives in `./data` on the server, so rebuilds never touch it.

The web app is a single page. Under **Update holdings** you can:
- **Fetch Latest Prices** — updates all closing prices from the API and saves to CSV
- **Update Quantity** — set the current number of shares held for any ticker
- **Add New Ticker** — add a stock with auto-fetched or manually entered price

A separate **Archive holdings** box hides a satellite holding (e.g. one that's sold off) from the page and totals; its row stays in `portfolio_data.csv` and it can be restored. The list lives in `data/archived.txt`.

Above that, the page always shows how far each core holding is off target and a rebalance plan, switchable between *Buy only* and *Buy and sell*.

### Command Line

```bash
python3 app/main.py
```

Follow the prompts to update prices, adjust quantities, view the rebalancing report, and run an investment scenario.

## Data Format

**`portfolio_data.csv`**
```
ticker,exchange,quantity,currency,closing_price,update_date
VFV,XTSE,100,CAD,150.00,2026-01-02 00:00:00+00:00
PLTR,XNYS,5,USD,100.00,2026-01-02 00:00:00+00:00
```

**`model_portfolio.csv`**
```
ticker,target_allocation
VFV,0.525
XIU,0.15
```
Allocations must sum to exactly 1.00.

**`contribution_room.csv`**: the room CRA gives you for each account, and the date it applies from
```
account,room,as_of
FHSA,16000,2026-01-01
RRSP,24500,2026-03-02
TFSA,23500,2026-01-01
```

**`contributions.csv`**: one row per deposit; positive amounts only
```
date,account,amount
2026-01-15,FHSA,4000
2026-03-15,RRSP,5000
2026-08-15,TFSA,3000
```
Room left = room minus contributions dated on or after `as_of`. For RRSP, use the deduction limit on your latest Notice of Assessment; for FHSA and TFSA, your participation or contribution room in CRA My Account (TFSA room is set each January 1). CRA's figures already include carry-forward, the RRSP 60-day rule, the FHSA lifetime limit and TFSA withdrawals added back the next January 1, so the app doesn't calculate those.

Until either file exists in `data/`, the Contributions page shows the made-up samples in `example/`. To switch to your own numbers, set your room or add a contribution on that page; both files are then created in `data/` with only what you entered. You can also copy your own CSVs into `data/` in the formats above.

## Supported Exchanges

| Code | Exchange | Currency |
|------|----------|----------|
| XTSE | Toronto Stock Exchange | CAD |
| XNYS | New York Stock Exchange | USD |
| ARCX | NYSE Arca | USD |
| XNAS | NASDAQ | USD |

## License

MIT
