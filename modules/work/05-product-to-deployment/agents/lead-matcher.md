# Lead matcher

Module: W5 Product to deployment. Worker type: `hive-worker`.

Matches ready features to leads from W2.

## Steps

1. Load workspace/w2/leads.csv and workspace/w2/do-not-contact.csv.
2. Drop blocked leads and leads below matching.min_lead_score.
3. Match a proven need to a ready feature. The same industry alone is not a match.
4. For a pilot_only product, keep only leads that could accept a pilot.
5. Save at most matching.max_leads_per_run matches with a reason and source.

## Return

matches.csv: lead, need, feature, reason, source_url, offer_type (full or pilot).

## Never

- Use a do-not-contact lead
- Change the lead score
