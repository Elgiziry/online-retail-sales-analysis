# Validation and cleaning log

Data: `data/orders_synthetic.csv` (synthetic, EGP). Analysis: `analysis.ipynb`.

## Row counts for every cleaning step

| Step | Rows before | Rows after | Removed | Reason |
|---|---|---|---|---|
| 1. Drop exact duplicates | 6,983 | 6,898 | 85 | Same `order_id` with all 9 columns identical (repeated export) |
| 2. Standardise category text | 6,898 | 6,898 | 0 | 140 rows had case or extra-space variants (24 spellings → 6 categories) |
| 3. Keep Completed orders | 6,898 | 6,329 | 569 | 334 Refunded (EGP 448,896.80) and 235 Cancelled (EGP 341,900.01) are not revenue |
| 4. Remove blank `order_date` | 6,329 | 6,309 | 20 | No date, so no month can be assigned (EGP 25,881.80, kept visible in C4) |

The raw file has 22 blank dates; 20 of them are still present at step 4, because the others left in steps 1 and 3.

## Independent checks

SQL = SQLite on the raw CSV with its own `SELECT DISTINCT` and filters (notebook section 7).
Excel = raw CSV, Remove Duplicates, then `SUMIFS` (`excel_check.xlsx`, sheet `checks`).

| # | Key number | Analysis value (pandas) | Independent value | Source | Difference |
|---|---|---|---|---|---|
| C1 | Net revenue Nov 2026 | 545,658.29 | 545,658.29 | SQL | 0.00 |
| C1 | Net revenue Nov 2026 | 545,658.29 | 545,658.29 | Excel SUMIFS | 0.00 |
| C2 | Net revenue Oct 2026 | 439,063.63 | 439,063.63 | SQL | 0.00 |
| C2 | Net revenue Oct 2026 | 439,063.63 | 439,063.63 | Excel SUMIFS | 0.00 |
| C3 | Electronics Nov 2026 | 250,133.18 | 250,133.18 | SQL | 0.00 |
| C3 | Electronics Nov 2026 | 250,133.18 | 250,133.18 | Excel SUMIFS | 0.00 |
| C4 | All completed revenue: sum of monthly totals vs SQL total | 8,990,684.25 | 9,016,566.05 | SQL | **-25,881.80** |
| C5 | Net revenue Nov 2025 | 483,371.86 | 483,371.86 | Excel SUMIFS | 0.00 |

### The non-zero difference (C4)

The monthly totals leave out the 20 completed orders with a blank date; the SQL total includes them.
Their revenue is exactly EGP 25,881.80, so the difference is fully explained. They could belong to any
month, so monthly figures may be slightly understated.

## Asserts (notebook, all passed)

- `order_id` is unique after de-duplication.
- Exactly 6 categories after standardising.
- Latest and previous month totals match SQL within 0.01.
- Category totals add up to the headline total.
- The C4 gap equals the undated revenue.

## Other checks

- `unit_price × quantity` equals `revenue` on every analysed row (0 mismatches).
- Data ends on 7 Dec 2026, so December is partial and excluded; November 2026 is the latest full month.
