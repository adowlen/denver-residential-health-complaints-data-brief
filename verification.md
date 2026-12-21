# Verification - Denver residential health complaints

## Pre-flight audit
Script: code/pull_and_build.py (pull + audit + stats in one run, 2026-12-21). Output: data/audit_output.txt.
- Zero/null sentinel handling: COMPLAINT_OUTCOME blank stays "unknown" and is excluded from outcome-share denominators (5,755 with an outcome, 2,232 blank, sum = 7,987 total, asserted in code). No numeric sentinel is mapped into an outcome bucket.
- Polarity / sentinel-filter check: no sentinel-based filter is used; the Founded group is an explicit text value whose Counter is recorded in audit_output.txt. Matched rows are exactly COMPLAINT_OUTCOME = "Founded"; excluded outcome-recorded rows are Unsubstantiated, Unfounded, Probable, Unenforcable, Suspected, Other as recorded.
- Numerator/denominator unit agreement: every share is complaints divided by complaints in the same stated population (all 7,987, or the 5,755 with an outcome); the two bases are never mixed in one figure and both are printed where a share is given.
- Counter of unique values: audit_output.txt records Counter for COMPLAINT_OUTCOME, COMPLAINT_STATUS, COUNCIL_DISTRICT, and NEIGHBORHOOD for all 7,987 rows, recorded before any categorical filter was applied, plus presence/range for all four date fields.
- Response intervals: 43 records with a response date before the open date are excluded from response figures and counted in the brief and in audit_output.txt.

## Join hygiene
No join was performed. The rental-register and assessor joins proposed in the original lead were not performed in this run and are recorded as incomplete in reviewer-notes.md. No internal control group from a join exists; the internal control used instead is a completeness cross-read: RECORD_OPEN_DATE is present on all 7,987 records while INCIDENT_DATE is present on only 1,906, so all timing uses the complete field and the incomplete fields' blank counts are printed. Physical scale: counts are complaint records at 3,438 distinct facility addresses; no lane-mile or unit scale applies, and address counts are never presented as unit counts.

## Methods checklist
- Base rates and exposure: no housing-unit denominator was pulled, so no per-unit rate is claimed anywhere; the brief states this prominently and prints counts with their populations.
- Direction of causality: no causal claim is made; the interpretation section names the workflow-state explanation as the strongest alternative for blank outcomes.
- Category and definition changes: outcome labels are reproduced as recorded, including the layer's own "Unenforcable" spelling; no time trend in outcome definitions is claimed. Open-year counts are reported as records opened, with a note that coverage or intake changes cannot be separated from incidence.
- Exact date range: records opened 2022-05-13 to 2026-12-18, pulled 2026-12-21; stated in the brief.
- Match rate: no join; not applicable (see join hygiene).
- Small counts: percentages on small counts carry the underlying count (district shares print n of outcome-recorded complaints; the smallest district base, District 11 at 141, is printed); other-outcome total of 24 is broken out by label.
- Official definitions: COMPLAINT_OUTCOME values are the layer's own labels, reproduced as recorded; no city standard is compared against, so no external definition is cited.

## Sync gate
README dependency list (python3, requests, matplotlib, Pillow) matches the imports in code/pull_and_build.py, code/charts.py, and code/hero_composite.py. Every number in brief-draft.md was cross-checked against stats.json after the final build (totals, outcome counts and shares, status counts, timing medians, district table, neighborhoods, repeat addresses, owners, open years, per-day derived figure).

## Story gate
Thesis (recorded before analysis, from the 2026-12-20 pick): what Denver renters report and what happens when they do - outcome split, response and closure timing, and repeat addresses and owners.
Cold reader: this run's cold read was performed by the building agent reading only the finished brief (no independent reader was available in the detached run; recorded as a limitation). Point returned: "Of 7,987 Denver residential health complaints, 47.3% of those with a recorded outcome are Founded, and 2,232 complaints carry no outcome at all" - matches the thesis in substance (outcome split is the brief's first finding). Most memorable number: 2,232, the no-outcome count, which is in the headline, the one-line summary, and the hero. Bored/lost point: the owner-entity paragraph - kept short in the brief, with the full table in stats.json; no figure changed.
Human-scale conversion: about 4.8 complaints opened per day over the 1,681-day window, labeled derived in the brief.
