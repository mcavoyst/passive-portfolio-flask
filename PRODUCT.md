# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

One person: the owner, a self-directed Canadian investor managing their own passive ETF portfolio. Uses it on phone and laptop about equally (phone via a home-screen shortcut over Tailscale). Not shared; no other audiences.

## Product Purpose

Keep a passive portfolio on its target allocation. Given current holdings and target weights, it shows how far each holding is off target and what to trade to fix it: buy only (nothing sold), or buy and sell. Success: the owner can open it, see what's off and by how much, and leave knowing exactly what to trade.

## Positioning

A private rebalancer: it splits holdings into a "core" passive portfolio that it rebalances and a "satellite" portfolio that is tracked but never touched. Buy only is the default plan; buy and sell is one switch away. Brokerages and trackers show value; this answers "what do I trade to get back on target".

## Operating Context

Five jobs, all routine:
- **See what's off and fix it**: one page answers which core holdings are off target and by how much, and what to buy (no selling) or buy and sell to get back on target. The balance page stays focused on that. Core / Satellite are secondary tabs on it (Core first); the deviation chart lives on its own History page, linked in the header.
- **Check how it's doing**: total value, core vs satellite, how far off target.
- **Record a purchase**: after buying at the brokerage, update share counts so the app matches.
- **Add a new holding**: add a ticker (exchange decides currency).
- **Check contribution room**: how close FHSA, RRSP and TFSA are to their limits, on their own Contributions page. Room comes from CRA's figure with an as-of date; the app subtracts contributions since then and encodes no CRA rules.

Prices fetch automatically on the first login of the day (price API has few credits); a manual fetch exists. USD/CAD rate comes from the Bank of Canada once a day.

## Capabilities and Constraints

- Flask + Jinja templates (`templates/`), one hand-written `static/style.css` (no CSS framework), Libre Franklin from Google Fonts. Server-rendered forms (POST then redirect with flash messages); no JS framework.
- Values in CAD; holdings may be CAD (XTSE) or USD (XNYS, ARCX, XNAS).
- Data is CSV on the server; single gunicorn worker.
- Single shared password login (APP_PASSWORD); tailnet-only.
- Terms: core, satellite, no-sell rebalancing, target allocation, investment scenario.

## Evidence on Hand

Real holdings live only in `data/` on the server (not in git). `example/` has sample CSVs (7 tickers) usable for previews. No logos or brand assets exist. The one chart (deviation over time) is drawn from `data/deviation_history.csv`, written on each page view, one row per day per core holding.

## Product Principles

1. One page, answer first: how far off target each holding is, then the trades that fix it. Everything else (updating holdings) stays collapsed at the bottom.
2. Trustworthy numbers: show when prices and the exchange rate were last updated; never imply freshness that isn't there.
3. Equally good on a phone and a laptop: no hidden columns or sideways scrolling for the core jobs.
4. Routine actions (record a purchase) take seconds; rare ones (add a ticker) stay out of the way.
