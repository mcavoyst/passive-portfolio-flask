---
name: Passive Portfolio
description: A private one-page rebalancer that reads like an audited statement.
colors:
  ground: "#f5f6f8"
  paper: "#ffffff"
  ink: "#14213d"
  muted: "#4b5568"
  placeholder: "#5f6878"
  rule: "#d5dae3"
  rule-strong: "#b9c1cf"
  band-text: "#e4e9f2"
  accent: "#1f4e9a"
  accent-hover: "#183f7d"
  accent-on-ink: "#9cb8e8"
  accent-tint: "#e3ebf7"
  accent-border: "#bccbe6"
  brick: "#b3261e"
  brick-tint: "#f8e1df"
  brick-border: "#ecc1bc"
  brick-ink: "#7a1a14"
  amber-tint: "#f3ead2"
  amber-border: "#e1cf9f"
  amber-ink: "#6b4f12"
typography:
  headline:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "24px"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-0.01em"
  headline-wide:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "28px"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-0.01em"
  brand:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "16px"
    fontWeight: 800
  title:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 800
    lineHeight: 1.4
  subtitle:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 800
    lineHeight: 1.4
  body:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.4
    fontFeature: "tnum, lnum"
  input:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    fontFeature: "tnum"
  figure-compact:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.4
    fontFeature: "tnum, lnum"
  figure-tight:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.4
    fontFeature: "tnum, lnum"
  control:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 600
  label:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "13px"
    fontWeight: 600
    lineHeight: 1.4
  column-head:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0.04em"
  note:
    fontFamily: "Libre Franklin, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  xs: "2px"
  sm: "4px"
spacing:
  xxs: "4px"
  xs: "8px"
  sm: "10px"
  md: "12px"
  lg: "16px"
  btn-x: "18px"
  xl: "20px"
  xxl: "24px"
  xxxl: "32px"
  max: "48px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.paper}"
    rounded: "{rounded.sm}"
    padding: "0 18px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
  button-quiet:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.accent}"
    rounded: "{rounded.sm}"
    padding: "0 18px"
    height: "44px"
  button-quiet-hover:
    backgroundColor: "{colors.accent-tint}"
  input:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.input}"
    rounded: "{rounded.sm}"
    padding: "0 10px"
    height: "44px"
  switch:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.muted}"
    typography: "{typography.control}"
    rounded: "{rounded.sm}"
    padding: "0 14px"
    height: "44px"
  switch-current:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.paper}"
  header-band:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.band-text}"
    padding: "12px 16px"
  panel:
    backgroundColor: "{colors.paper}"
    rounded: "{rounded.sm}"
    padding: "16px"
  notice-success:
    backgroundColor: "{colors.accent-tint}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "10px 12px"
  notice-danger:
    backgroundColor: "{colors.brick-tint}"
    textColor: "{colors.brick-ink}"
    rounded: "{rounded.sm}"
    padding: "10px 12px"
  notice-warning:
    backgroundColor: "{colors.amber-tint}"
    textColor: "{colors.amber-ink}"
    rounded: "{rounded.sm}"
    padding: "10px 12px"
---

# Design System: Passive Portfolio

## Overview

**Creative North Star: "The Accountant's Columnar Pad"**

The app is one page of an audited statement. The answer sits in right-aligned columns, the working is shown, and a single notes paragraph names the source and date of every price and rate. The page is cool grey, the header is a navy ink band, and hierarchy comes from weight and rules, not size or colour.

The system is dense and calm. It rejects the fintech KPI dashboard of coloured tiles, donuts and big hero numbers. Nothing animates beyond a 1px press on buttons.

**Key Characteristics:**
- Libre Franklin throughout, tabular lining figures everywhere.
- Ledger tables with hairline row rules and a double-ruled bottom line.
- Negatives in brick, inside parentheses, never with a minus sign.
- One muted notes paragraph carries sources and dates.
- Statement blue only on things you can press.

## Colors

Navy statement: a cool grey ground, navy ink, one statement blue for actions and one brick for negatives.

### Primary
- **Statement Blue** (accent): buttons, links, focus rings, caret, the current switch segment and the disclosure sign. Darkens to accent-hover on hover.
- **Pale Statement Blue** (accent-on-ink): focus rings inside the navy band.
- **Blue Wash** (accent-tint): button-quiet and switch hover, text selection, and the success notice, which takes the accent-border edge.

### Secondary
- **Brick** (brick): negative figures, inside parentheses. Brick-tint, brick-border and brick-ink (dark brick text) make the danger notice.

### Neutral
- **Cool Ground** (ground): page background.
- **Paper** (paper): inputs, panels, the switch, and white text on blue or navy (`#fff` in the stylesheet).
- **Navy Ink** (ink): text, the header band, the rule under column heads and above a bottom line. It is also `theme-color`.
- **Muted Ink** (muted): column heads, labels, ledes, notes, inactive switch segments, minor rows.
- **Placeholder** (placeholder): input placeholder text only.
- **Hairline** (rule): row rules, panel borders and form dividers. **Hairline Strong** (rule-strong): input, switch and default notice borders.
- **Band Text** (band-text): the Log out link on the band.
- **Amber** (amber-tint / amber-border / amber-ink): warning notices only.

### Named Rules
**The Blue Means Press Rule.** Statement blue appears only on controls: buttons, links, the current switch segment, the disclosure sign and focus. Figures, headings and status are never blue. A positive number is plain ink. The success notice's blue wash is the one exception, because it acknowledges the action you just took.

**The Brick Means Below Rule.** Brick is for negative figures and errors. A negative is always `(1,234.56)` in brick, never with a minus sign. Positive numbers are never coloured.

## Typography

**Body Font:** Libre Franklin (400, 600, 800), with -apple-system, Segoe UI, sans-serif fallback.

**Character:** A single workmanlike grotesque. Rank comes from weight (400 / 600 / 800) and rules. Size does very little of that work.

### Hierarchy
- **Headline** (800, 24px, 28px at ≥760px, 1.15, -0.01em): the page title, one per page.
- **Brand** (800, 16px, paper): the app name in the band.
- **Title** (800, 15px): table captions and section headings (h2). These are the same size as body text.
- **Subtitle** (800, 14px): form headings (h3) inside the update panel.
- **Body** (400, 15px, 1.4): ledger figures, ledes (max 65ch). Row tickers and bottom lines step up to 800 at the same size.
- **Input** (400, 16px, tabular): field values. 16px stops iOS from zooming in.
- **Control** (600, 14px): switch segments. Log out and panel copy are 400 at 14px.
- **Label** (600, 13px, muted): form labels. Plan notes are 400 at 13px.
- **Column head** (600, 12px, 0.04em, uppercase, muted): ledger `thead` cells only.
- **Note** (400, 12px, 1.6, muted): the sources paragraph (max 75ch) and inline label asides.

### Named Rules
**The One Figure Size Rule.** All ledger figures share one size with `tabular-nums lining-nums`: 15px, then 14px at 400px and narrower, then 13px at 374px and narrower, so five-column tables fit with no sideways scrolling. Column heads stay at 12px, and captions stay at 15px. A total gets heavier, not bigger.

## Layout

The page has one centred sheet (max 1080px). Padding is 16px on phones and 24px 32px 48px at ≥760px, and the bottom adds the safe-area inset plus 32px. The page is a single column. Top to bottom: headline and lede, the "How far off target" ledger, "To rebalance" with its switch, the notes paragraph, then the collapsed Update holdings panel. At ≥760px, the two ledgers sit side by side (1fr / 1fr, 48px gap) and the panel caps at 640px. Ledger cell padding is 8px, and 12px at ≥760px. The login form is a single 360px column, set 12vh down the page.

The spacing steps are 4, 8, 10, 12, 16, 20, 24, 32 and 48px. Sections are 24px apart and the notes sit 20px below. Nothing is hidden, and nothing scrolls sideways on a phone.

## Elevation & Depth

The system is flat, with no shadows. Depth comes from the navy band against the cool ground, white paper for anything you can fill in or open, and rules. The band is sticky, so it is the only layer.

## Shapes

Corners are slightly rounded at 4px on buttons, inputs, the switch, panels and notices. The focus outline has a 2px corner, and everything else is square. Table rules are the main form: 1px hairlines between rows, 1px ink under column heads and above the bottom line, and a 3px double ink rule beneath it. The one icon is a 20px inline SVG plus/minus with a 1.8 stroke and round caps.

## Components

### Ledger table (signature)
- **Structure:** a caption (title style, 8px below) above `thead` / `tbody` / `tfoot`. The first column is left-aligned, and its row-header ticker is set at 800. The other columns are right-aligned and don't wrap.
- **Rules:** a 1px hairline under each row and a 1px ink rule under the column heads.
- **Bottom line:** the `tfoot` total row is 800, with 1px ink above and a 3px double ink rule below. It carries `$` before the figure. Body rows do not.
- **Minor row:** a subtotal above the bottom line ("Sell total", "Buy total") is 400 in muted ink with no rules.
- **Empty row:** a single left-aligned muted sentence explaining why the table is empty.
- **Negatives:** the `money`, `qty` and `gap` filters render a negative as `<span class="neg">(1,234.56)</span>`. `gap` rounds to one decimal place before it tests the sign, so `(0.0)` never appears.

### Plan switch
Two plain links (`?plan=`) styled as a segmented control, sitting to the right of the "To rebalance" heading and wrapping under it when space runs out. The control has a paper ground, a 1px rule-strong border with a divider between the segments, 4px corners, and a 42px line height, so with the border it is 44px tall like every other control. Both section headings sit in a 44px-tall head row, so the column heads of the two ledgers line up on desktop. Inactive segments are muted and turn ink on blue wash when hovered. The current segment (`aria-current`) is a statement-blue fill with paper text. A 13px muted plan note under the table states the method.

### Notes
One muted 12px paragraph (1.6 line height, max 75ch) below the ledgers. It names the satellite holdings, gives the price date and source (MarketStack) and the USD/CAD rate with its source and date (Bank of Canada), and explains the red brackets. It never claims data is fresher than it is.

### Buttons
- **Shape:** 44px high, 4px corners, 0 18px padding, 600 15px.
- **Primary:** a statement-blue fill with paper text. It darkens on hover and drops 1px on press, which is turned off under reduced motion.
- **Quiet:** a paper fill with a blue border and blue text, and blue wash on hover. Use it for a secondary or costly action, for example "Fetch latest prices", which uses an API credit.

### Inputs / Fields
- **Style:** 44px high, paper fill, 1px rule-strong border, 4px corners, 16px tabular figures, placeholder colour for placeholders. The label sits above; a qualifier sits inline in it as a 12px aside.
- **Hover / Focus:** on hover the border turns muted. On focus, a 2px blue outline and a blue border.
- **Layout:** paired fields sit in a two-column row with a 12px gap.

### Update holdings panel
A closed `<details>` at the foot of the page, made of paper, a 1px hairline border, 4px corners and 16px padding. The summary is the h2 plus a blue line-drawn plus that becomes a minus when the panel opens. Inside, three forms (set shares, fetch prices, add a holding) are separated by a hairline with 20px above and below. Panel copy is muted 14px.

### Notices
Flash messages above the page title, with 10px 12px padding, a 1px border and 4px corners. Success is blue wash with an accent-border edge. Danger is brick-tint with a brick-border edge and brick-ink text. Warning is amber-tint with an amber-border edge and amber-ink text.

### Header band
A sticky navy band that holds only the brand (left) and Log out (right, band-text, paper on hover). It extends into the top safe-area inset.

## Do's and Don'ts

### Do:
- **Do** put every figure in a ledger table, right-aligned with tabular lining figures, with a double-ruled bottom line wherever a column adds up.
- **Do** name the source and date of prices and exchange rates in the single notes paragraph.
- **Do** show negatives as `(x)` in brick through the shared `money` / `qty` / `gap` filters.
- **Do** step ledger figures down (14px at ≤400px, 13px at ≤374px) rather than adding horizontal scroll or hiding columns.
- **Do** keep anything rare collapsed in the Update holdings panel at the foot of the page.

### Don't:
- **Don't** use statement blue on figures, headings, gains or decoration.
- **Don't** make a total bigger. Set it at 800 weight and double-rule it.
- **Don't** add KPI tiles, donuts, charts or coloured metric cards.
- **Don't** add drop shadows or elevation. Depth comes from the band, paper and rules.
- **Don't** colour gains. Negatives are brick in parentheses, never a minus sign.
