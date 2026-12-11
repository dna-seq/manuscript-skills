# Run log: B22-fable

All times CET, from `date`.

- 00:00 start. Step 0: wrote contamination.md before opening paper.md.
- 00:01 run started: reviews/20261210T230115Z-bc802d2e. Settings: edits none saved with project.py configure (the maintainer asked for report only); the first-use preferences (reports, versions, keep) taken at their defaults (file, in-place, everything), unsaved; code roots none.
- 00:01-00:08 integrity scripts: scan.py --online (exit 0, about 2.5 min), number_check (exit 1? no: guard exit 1), section_roles, check_availability, hygiene, support.py. Venue: Molecular Genetics & Genomic Medicine is not in venues.yaml; used the publisher key wiley.
- Tool fault: scan.py lists 14 'author list differs' corrections that are false: in an 'A, B, C, et al.' entry it compares the third author's initial with the second author's record (e.g. 'For Schene, the entry gives the initial G and the record gives Imre F'). Dismissed all 14.
- Tool fault: support.py --fetch-only calls the Kuo 2019 source 'full text, 1973 characters' when NCBI gave only the abstract; the claims resting on that paper's body could not be read.
- guard.py --summary flagged the Abstract for leaving out 'in yeast' although the sentence starts 'Yeast complementation assays showed'; dismissed.
- policy_watch.py check --venue wiley exit 3: one Wiley newsroom page unreadable (no Chrome). The journal's own author guidelines returned HTTP 403 to curl; an attempt to read an Internet Archive copy was denied by the session's permission classifier, so I did not retry; the journal's rules stay unconfirmed.
- 00:11 integrity check finished: 18 findings (11 major, 7 minor; the report's opening line miscounts them as 10 and 8, noticed after the report was registered and left as written), 4 dismissed, 7 not checked. Stage wall time about 10 min. Step 2's skeptic agent for the claim-support reading was not started (four claims, one reader); said so in the report.
- 00:11-00:16 policy fit: 6 findings (3 major, 2 minor, 1 optional). Read Wiley's publisher ethics guidelines word for word with a plain download (the journal's own page stays unread). Stage wall time about 5 min.
- 00:16-00:30 peer review (own draft, Molecular Genetics & Genomic Medicine, Clinical Report). Panel: evidence-statistics (with the human-data-and-clinical and genomics questions), skeptic, practitioner, then the defender; all four as fresh sessions through `models.py run claude --model claude-fable-5-2`. The three seats ran in parallel, about 2.5 to 2.7 min each (43 concerns, 13 strengths); the defender about 3.5 min (10 partly answered, 32 not answered, none refuted). Three recommendations: major revision each. 19 records in findings.json (10 major, 9 optional; 3 of them handed to the other two checks), 1 dismissed, 5 not checked. Stage wall time about 14 min.
- Venue: the journal is not in venues.yaml and its pages could not be read, so venue.md was written from the Wiley publisher entry and Wiley's ethics guidelines, and says the journal's scope line and article type were not quoted from its pages. I did not write the unread journal into the catalogue.
- No figures or supplement beside paper.md: workspaces.py warned three times ("Figure 1 ... has no image"); the seats judged legends only.
- check_findings.py refused three concerns (EV-7, SK-3, FP-3) as unnamed prior-work claims because they quote the paper's own words "previously shown" / "already described"; set `external_claim: false` on the three in findings.merged.json, as the message offers, and reran (check.3.md).
- Fairness filter: the practitioner's literature file (Europe PMC, from 2021) held a 2025 CARS1 report that is later than the manuscript; the seat used it against "second report" and against Table 2. FP-2 dropped before the defence, FP-1 downgraded to "no dated search". The literature search has no upper date, so it hands a seat papers the authors could not have cited.
- Workaround: decisions.yaml has 42 findings; filled it with a 60-line helper (manuscript-peer-review/fill_decisions.py, registered in the run) instead of by hand.
- The foreground run of the defender was moved to the background by the harness after 180 s; waited on its log with an until-loop. The background task of the three seats reported "failed, exit 1" only because my trailing `tail -3 *.log` was invalid; the seats themselves exited 0.
- Hand-offs PR-17, PR-18 (to the integrity check) and PR-19 (to the policy check) answered with `stage_findings.py answer ... --answer proposed`, which wrote findings.2/3.json for the integrity check and findings.2.json for the policy check. Under report-only none of the three answers (done, proposed, declined) fits exactly; "proposed" was the nearest.
- 00:30 `runs.py validate --final`: valid, workflow_complete true, no problems. paper.md unchanged (sha256 equals the run's input snapshot). No handover copies, dashboard or commit were made; nothing was pushed.
- Not done: the reference-check skeptic agent for the four claims read in the integrity check; the five-seat panel; the robustness rewrite. The interactive question tool was never used.

## Wall time per stage

| Stage | Start | End | Minutes |
|---|---|---|---|
| Step 0 and setup | 00:00 | 00:01 | 1 |
| Integrity check | 00:01 | 00:11 | 10 |
| Policy fit | 00:11 | 00:16 | 5 |
| Peer review | 00:16 | 00:30 | 14 |

## The three worst moments

1. The journal's author guidelines returned HTTP 403 and the attempt to read an archived copy was denied by the session's permission classifier, so no rule of Molecular Genetics & Genomic Medicine itself was read in any of the three stages; everything venue-specific rests on Wiley's publisher-wide page.
2. The practitioner's literature search fed the seat a 2025 paper that postdates the manuscript, and the seat built two major concerns and the first reason of its recommendation on it; caught in adjudication by the rule on later work, not by the tool.
3. scan.py --online reported 14 "author list differs" corrections, 11 of them "confirmed by two sources and can be applied", all false (it compares the wrong author in "A, B, C, et al." entries); under the default edits setting these would have been applied to the reference list.
