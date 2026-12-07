---
version: 1
slug: "templates-buy-html"
primary_target: "templates/buy.html"
related_targets: ["templates/base.html","templates/overview.html","templates/holdings.html","templates/login.html","static/style.css"]
---

# Surface brief: Passive Portfolio app (Buy, Overview, Holdings)

Scope: the whole signed-in app plus login. Mode: Operate. Single user, phone and laptop equally.
Job: decide what to buy (first), check where the portfolio stands, record purchases, add holdings.
Constraints: Flask + Jinja server-rendered forms, no JS framework; every number visible and sourced; high density; calm, not a game.
Memorable moment: the bottom line of every statement double-ruled, with the price date and FX source footnoted under it.

## Direction contract

THESIS: The app reads like an audited statement: the answer (shares to buy, cost, total) set in aligned columns with its working and sources shown. It refuses the fintech KPI-tile dashboard of coloured cards and donuts.

OWN-WORLD: Cool grey ground #f5f6f8, navy ink #14213d header band and text, statement blue #1f4e9a only for actions and the current tab, red #b3261e for negatives shown in parentheses, hairline #d5dae3 rules. (Palette changed from ledger green to navy statement at the user's request, 2026-12-06.) Libre Franklin throughout with tabular lining figures; one figure size; rank by weight, rules, and a double underline under every bottom line; superscript footnote markers tie figures to sources.

STORY: Opens on Buy and sees exactly what to buy, trusts it because prices and the USD/CAD rate are dated and sourced, buys at the brokerage in the listed order, then records new share counts on Holdings. Overview answers "where do I stand" at the same density.

FIRST VIEWPORT: Phone 390: dark header band (app name left, core total right); h1 "Buy plan" with a one-line rule of how it works; cash field and Plan button (44px) side by side; plan table Ticker / Shares / Price¹ / Cost with a double-ruled "Total to buy" and "Left over"; then Core weights Now / After / Target / Gap; footnotes; bottom tab bar Buy / Overview / Holdings. Desktop: tabs move into the header; plan and weights sit side by side in a centred statement column.

FORM: Accountant's columnar pad, #1 of my seven grounded candidates (chosen by the user as the pick card). seed:f400cb1e20bcc57f

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

REVISION 2026-12-06 (user feedback: "a bit much for something so simple", no tabs): the three tabs are gone. The surface is now one page, templates/index.html at `/`. It shows "How far off target" (Now / Target / Off, pts / Off, $), then "To rebalance" with a Buy only / Buy and sell switch, then satellite and source notes, then a collapsed "Update holdings" panel. The cash-amount Investment Scenario screen is removed from the web app; it stays on the command line. The palette is navy statement (see OWN-WORLD).
