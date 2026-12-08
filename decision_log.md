# Decision log

All numbers come from `analysis.ipynb` on the synthetic data (EGP).

## Decision 1: Report net revenue from Completed orders only

- **Decision:** Exclude Refunded and Cancelled orders from revenue.
- **Reason:** The sales manager needs money the business kept; refunded and cancelled orders did not stay as sales.
- **Evidence:** 334 refunded orders worth EGP 448,896.80 and 235 cancelled orders worth EGP 341,900.01 (after removing duplicates).
- **Alternative:** Report gross order value. Rejected because it would add EGP 790,796.81 that was never kept.
- **Impact:** Every headline, share and comparison is net revenue.
- **Limitation:** The file has no refund date, so a refund is removed from the month of the original order.

## Decision 2: Keep the large bulk orders

- **Decision:** Do not remove orders with 15 or more units.
- **Reason:** Price × quantity matches revenue and nothing shows they are errors.
- **Evidence:** 25 completed bulk orders total EGP 420,162.10. Only 1 is in Nov 2026 (EGP 13,073.94). Without bulk orders Nov 2026 is EGP 532,584.35 and Oct 2026 is EGP 435,576.13, so November is still clearly higher.
- **Alternative:** Delete or cap them as outliers. Rejected because removing real-looking sales without proof of error changes the total.
- **Impact:** Totals include all completed sales; the conclusion does not depend on this choice.
- **Limitation:** The data has no customer type, so I cannot confirm these were business buyers.

## Decision 3: Exclude orders with a blank date from monthly figures

- **Decision:** Set aside completed orders that have no `order_date`, and report their value.
- **Reason:** A month cannot be assigned without a date.
- **Evidence:** 20 completed orders, EGP 25,881.80.
- **Alternative:** Fill the date from the order number sequence. Rejected because the filled date would be a guess presented as data.
- **Impact:** All-time monthly sum is EGP 8,990,684.25 instead of EGP 9,016,566.05.
- **Limitation:** Some of these orders may belong to Oct or Nov 2026.
