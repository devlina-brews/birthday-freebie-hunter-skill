# Deep Research & Offer Crawler Protocol

When hunting for birthday offers, do not rely on a single generic search. Run a **4-stage crawl** to filter out outdated blogspam and surface live, high-value offers.

## Stage 1: Seed & Aggregator Mining
Query established deal aggregators and community threads for the user's target region (`{COUNTRY}` / `{CITY}`) and current year (`2026`):
- `"birthday freebies" {COUNTRY} 2026 reddit`
- `"birthday rewards" no purchase required {COUNTRY} 2026`
- `"free birthday delivery" OR "birthday gift delivered" {COUNTRY}`
- `site:reddit.com/r/Frugal OR site:reddit.com/r/freebies "birthday" 2026`

## Stage 2: Category-Specific Vertical Crawls
Run targeted queries across high-yield verticals:
- **Beauty & Wellness:** `(Sephora OR Ulta OR Nykaa OR Bath & Body Works OR Kiehl's) birthday gift 2026 terms`
- **Food & Beverage:** `(Starbucks OR Krispy Kreme OR Domino's OR Dunkin OR Panera) birthday reward free 2026`
- **Digital / SaaS / Newsletters:** `(Substack OR Audible OR Spotify OR Canva OR Notion) birthday offer OR discount 2026`
- **Home Delivery / D2C Boxes:** `"birthday box" OR "birthday sample" free shipping no purchase 2026`

## Stage 3: Primary Source Verification (Anti-Hallucination Rule)
Aggregators frequently list dead offers. For every promising brand found in Stages 1–2:
1. Fetch the brand's official Loyalty FAQ / Terms & Conditions page (`WebFetch` or `scripts/scrape_offers.py`).
2. Verify **four mandatory data points**:
   - Does it still exist in 2026?
   - Is a minimum purchase required? (Look for fine print like *"with any $10+ purchase"* or *"shipping fees apply"*).
   - What is the **cutoff window**? (e.g., "Account must be created at least 7 days before birth date").
   - What is the **expiration window**? (e.g., "Valid on birthday only" vs. "Valid all birthday month").

## Stage 4: Home-Delivery & Zero-Spend Filtering
If the user requests **no-spend home delivery**:
- Prioritize brands offering **free shipping on birthday tier redemptions** (e.g., Sephora Rouge/VIB online birthday gift redemption, D2C beauty/snack brands with free birthday dispatch, or food delivery apps offering $0 delivery + free birthday item credits).
- Explicitly flag if an online-only freebie charges standard shipping so the user isn't surprised at checkout.
