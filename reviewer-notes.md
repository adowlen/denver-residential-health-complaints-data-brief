# Reviewer notes - Denver residential health complaints

Thesis (recorded before analysis, from the 2026-12-20 pick): what Denver renters report about housing conditions and what happens when they do - how complaints split by neighborhood and outcome, how fast the city first responds and closes, and which addresses and owner entities repeat.

Claims most likely to be challenged:
- The Founded share (47.3%) rests on the 5,755 outcome-recorded complaints only; 2,232 blank-outcome records (27.9%) could move it in either direction if their outcomes were recorded. The brief prints both bases.
- The median response interval of 0 days is a date-granularity artifact risk: dates are day-level, so it means response date equals open date on the recorded dates, not a measured service speed. The brief says so explicitly.
- Repeat-address counts (top address 131) are facility-address counts; a large complex has more units and more potential complainants. No per-unit rate is claimed.
- Owner-entity counts are unmerged name strings, not portfolio totals.

Incomplete methods checks:
- The proposed joins against the licensed rental register (published 2026-10-20) and the assessor ownership layer were NOT performed in this run. No joined claim is made.
- Exposure: no housing-unit denominator was pulled, so no per-unit complaint rate by neighborhood or district is computed; counts only, labeled as such.
- INCIDENT_DATE is blank on 76.1% of records, so no incident-to-open lag is computed.

Surprising findings:
- INITIAL_RESPONSE_DATE is blank on 42.2% of records and INCIDENT_DATE on 76.1% - the timing and incident fields are far less complete than the open and close dates.
- Complaint volume by open year rises through 2026 (2,130 opened through Dec 18, 2026 vs 1,795 in all of 2025); this brief reports the counts without attributing the rise, since register coverage or intake changes cannot be separated from complaint incidence in this layer alone.
