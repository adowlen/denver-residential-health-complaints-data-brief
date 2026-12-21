# Denver residential health complaints: 2,723 Founded, 2,232 with no outcome recorded

**One-line summary:** Of 7,987 residential health complaints opened in Denver from May 13, 2022 to December 18, 2026, 5,755 carry a recorded outcome and 2,723 of those (47.3%, derived) are recorded as Founded, while 2,232 complaints (27.9%, derived) carry no outcome at all.

## The register

Denver's Residential_Health_Complaints layer records 7,987 complaints. Every record carries a RECORD_OPEN_DATE; the open dates run from 2022-05-13 to 2026-12-18.

- By open year: 835 in 2022 (from May 13), 1,549 in 2023, 1,678 in 2024, 1,795 in 2025, and 2,130 in 2026 (through December 18). These are counts of records opened, not rates; no housing-unit denominator is used in this brief, so no per-unit complaint rate is claimed.
- Human scale, derived: 7,987 complaints over the 1,681-day open window is about 4.8 complaints opened per day.
- Status: 7,750 records are Closed, 142 In Progress, 78 Case Review, 14 Canceled, and 3 in other statuses.
- The layer carries no complaint-category field. The grain of this brief is address, neighborhood, district, outcome, and timing, not complaint type.

## Outcomes

Of the 7,987 complaints:

- 5,755 carry a recorded COMPLAINT_OUTCOME; 2,232 (27.9%, derived) are blank in that field and are excluded from every outcome share below. The blank share is printed here, not dropped.
- Founded: 2,723, which is 47.3% of the 5,755 with an outcome (derived) and 34.1% of all 7,987 (derived).
- Unsubstantiated: 2,979. Unfounded: 29. All other recorded outcomes together: 24 (Probable 9, Unenforcable 9, Suspected 4, Other 2, as recorded).

By council district, the Founded share of outcome-recorded complaints ranges from 30.4% in District 1 (112 of 369) to 54.3% in District 6 (257 of 473) and 54.2% in District 5 (280 of 517). District 10 records the most complaints, 1,677, with a Founded share of 48.7% (576 of 1,183). District counts are counts, not rates; districts differ in housing stock, and this brief makes no per-unit district comparison.

The neighborhoods with the most complaints are Capitol Hill (487), Five Points (432), North Capitol Hill (373), Washington Virginia Vale (330), and Hampden (301). These are counts, not rates.

## Response and closure timing

Timing fields are incomplete, and the gaps are part of the record:

- INCIDENT_DATE is blank on 6,081 of 7,987 records (76.1%, derived). Only 1,906 records carry an incident date (range 2022-05-17 to 2026-12-16), so this brief uses RECORD_OPEN_DATE, which is present on all 7,987, for every timing calculation.
- INITIAL_RESPONSE_DATE is blank on 3,367 records (42.2%, derived). On the 4,577 records with a non-negative open-to-response interval, the median interval is 0 days at the layer's date granularity, and 3,348 (73.1%, derived) record a response date equal to the open date. 43 records record a response date before the open date and are excluded from the response figures; they are counted here.
- DATE_CLOSED is present on 7,764 records. On those, the median open-to-close interval is 20 days, the mean is 34.2 days, and the 90th percentile is 75 days (all derived from the recorded dates).

A median of 0 days at date granularity means the recorded response date matches the recorded open date; it does not measure hours, and this brief does not treat it as a same-day service standard result.

## Repeat addresses and owner entities

Complaints concentrate at a smaller set of facility addresses:

- The 7,987 complaints sit at 3,438 distinct FACILITY_ADDRESS values.
- 346 facility addresses carry 5 or more complaints, and those addresses together account for 3,607 complaints (45.2% of all complaints, derived).
- The facility address with the most complaints is 11100 E DARTMOUTH AVE, DENVER, CO 80014, with 131 complaints, followed by 7100 E MISSISSIPPI AVE, DENVER, CO 80224 (59) and 1200 S ONEIDA ST, DENVER, CO 80224 (47). A facility address can contain many units; these are address counts, not unit counts, and a high count at a large complex is not by itself a per-unit rate.
- OWNER_ENTITY_NAME is recorded as a name string, unmerged, on 7,374 records and blank on 613. The string with the most complaints is HOUSING AUTHORITY OF THE CITY & COUNTY OF DENVER (234), followed by LOFT 9 APARTMENTS OWNER LLC (128) and PRCP-CO SPYGLASS CREEK LLC (106). Name strings are reproduced as recorded; this brief does not merge variants or treat a string count as a portfolio total.

The joins proposed in the original lead, against the licensed rental register published 2026-10-20 and the assessor ownership layer, were not performed in this run; that limit is recorded in verification.md.

## What this might mean

One reading is that the outcome field itself is the first gap: more than one in four complaints (2,232 of 7,987) close or sit in the register with no recorded outcome, so any Founded share computed from this layer describes only the 5,755 complaints the register resolves on paper. The strongest alternative explanation is that a blank outcome is a workflow state, not a missing decision: 220 of the complaints are not Closed, and outcomes may be recorded in a system this layer does not mirror, or recorded after the pull date of 2026-12-21. The layer as published cannot separate those cases, and this brief does not choose between them.

## Who can act

- **Denver Department of Public Health and Environment (DDPHE):** controls the residential health complaint register and its outcome recording. Concrete action: record an outcome, or a recorded reason an outcome is not yet recorded, for each of the 2,232 complaints that currently carry none, and populate INCIDENT_DATE and INITIAL_RESPONSE_DATE or document why they are blank. Cost class: low-cost operational change (a records step within an existing program). Outcome measure: the blank-outcome count and the blank incident-date and response-date counts in the next pull of Residential_Health_Complaints.
- **Denver City Council:** controls oversight of the residential rental licensing program and habitability enforcement. Concrete action: review the repeat-address concentration (346 facility addresses with 5 or more complaints, 3,607 complaints) against the licensed rental register when setting inspection priorities. Cost class: low-cost operational change for a review; any added inspection capacity is a budget decision. Outcome measure: complaints per repeat facility address and the Founded share on the next pull.

## Methods and limits

- Source: Denver Open Data Catalog, Residential_Health_Complaints, ArcGIS FeatureServer layer 0, 7,987 complaints, pulled 2026-12-21. Fields used are listed in sources.md.
- Exposure: no housing-unit or rental-unit denominator is used; every geography and address figure is a count, and outcome shares use only the 5,755 outcome-recorded complaints as their denominator, with the 2,232 blank-outcome records printed alongside.
- Dates are recorded at day granularity. Response and closure intervals are differences of recorded dates.
- No dataset join was performed in this run.
