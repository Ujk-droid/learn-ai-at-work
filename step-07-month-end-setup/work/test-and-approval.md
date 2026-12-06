# Step 07: Test and approval

## 1. Test by results

Run 1 with an empty corrections.csv did not match Step 02 (bands 19,521.96 / 12,722.96 / 5,304.66 / 1,414.76; unallocated 5,583.37). The gap of 3,170.15 was the three payments a person confirmed in Step 01 (PAY-9035 50.49, PAY-9036 281.05, PAY-9038 2,838.61). Step 02 was right; I recorded those confirmations in corrections.csv. Run 2 matched Step 02 to the cent: 36,878.25 with the disputed invoice, 35,794.19 without, unallocated 2,413.22.

## 2. Hold test (policy 4.1)

Only Harbourline, INV-4141 72 days overdue; no account is more than 10 percent over its limit. Final-notice stage: INV-4161, 58 days.

## 3. Correction re-run

After PAY-9037 for INV-4220 (confirmed by Ben by phone), total 36,382.79 with disputed, 35,298.73 without, 1-30 band 11,946.45, unallocated 1,917.76. Exactly 495.46 moved; nothing else changed.

## 4. Same result, fresh thread

The copperleaf-month-end skill gave the same report line for line.

## 5. Approval

Approved by Rosa, Finance Manager, on 6 December 2026. Covers instructions.md, skill/copperleaf-month-end/SKILL.md, build_report.py and corrections.csv, as committed with this file. Any change to these files needs a new approval.
