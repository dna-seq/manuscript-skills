# eLife: checklist for adapting a manuscript

- **Publisher:** eLife
- **Journal impact factor:** not recorded
- **Access:** not recorded
- **Fields:** general, genomics, bioinformatics, aging
- **Article types:** not recorded
- **How this entry was checked:** checked against the journal's own pages. The AI policy was last read on 2026-10-15.
- **Author guidelines:** https://reviewer.elifesciences.org/author-guide/journal-policies
- **AI policy page:** https://reviewer.elifesciences.org/author-guide/journal-policies

## AI policy

**AI-policy work:** 2 points (moderate). AI help is allowed if declared; only explicitly recorded exemptions apply (1 point). It also lists extra work (1 point): "no AI-generated striking images".

- **If AI corrected the spelling, grammar or clarity of text the authors wrote** (AI use "polish"): Allowed; declare it. No applicable language-polish exemption has been recorded.
- **If AI substantially reworded or restructured text the authors wrote** (AI use "revision"): Allowed; declare it.
- **If AI wrote new sentences or sections** (AI use "drafting"): Allowed; declare it.
- **If what AI did to the text has not been established** (AI use "unknown"): Allowed; declare it.
- **What AI may do in the writing:** AI help is allowed if declared; only explicitly recorded exemptions apply.
- **Uses that need no declaration:** none listed in the recorded policy.
- **Prompts:** not asked for.
- **Screening for AI text:** plagiarism checks only.
- **Whether declared AI use counts against the paper:** the page does not say.
- **Reviewers and AI tools:** reviewers may use AI tools.
- **AI in images and figures** (not counted in the points):
  - Not researched; read the live page.

## Now that the journal is chosen

These can be done on the current draft.

- [ ] Length: the abstract at most 200 words (recommended, not required) and the body about 5000 words (recommended, not required; the main text, excluding the Materials and methods, References, and Figure legends).
  - On the abstract, the page says: “The abstract would normally be 150–200 words.”
  - On the body, the page says: “There is no maximum length for Research Articles, but we suggest that authors try not to exceed 5,000 words in the main text, excluding the Materials and methods, References, and Figure legends.”
  - On what the body's limit counts, the page says: “There is no maximum length for Research Articles, but we suggest that authors try not to exceed 5,000 words in the main text, excluding the Materials and methods, References, and Figure legends.”
- Abstract headings:
  - Not researched; read the live page.
- Required sections (add the headings now; their final contents may wait for the last stage):
  - [ ] Introduction
  - [ ] Results
  - [ ] Discussion
  - [ ] Materials and Methods
  - The body's sections may come in another order than the one listed. The page: “The main text of the article should usually be structured and ordered as follows: Introduction; Results; Discussion; Materials and Methods”
- Other rules the editors check on arrival:
  - Not researched; read the live page.
- Rules of the author guidelines for the first submission: not researched; read the live page.

## At the end, once the code, data and results are final

These wait until the software version, data and results will not change again; done earlier, they have to be done twice.

- Software and availability (archived release, its DOI and the versions quoted in the paper):
  - Not researched; read the live page.
- The AI-use statement goes in:
  - [ ] Materials and Methods
- and states:
  - [ ] use
- Extra work this journal asks for about AI:
  - [ ] no AI-generated striking images
- Penalties the journal states: none found.

## What can and cannot be verified

Apply the current rules for the article type, including its exemptions.

- Visible in the files you supply: counts, headings, the required statements and where they sit, links.
- Testable with the materials: whether references support the claims, and whether deposited code and data exist and run.
- Known only to the authors: which tools were actually used, the drafting history, complete logs and human oversight.
- Up to the editors: how the policy is interpreted, whether text is attributed to AI, and what screening finds.

A conflict with the policy is the authors' decision; these checks are advice.

## Policy pages (to re-read them: `policy_watch.py check --venue elife`)

- https://reviewer.elifesciences.org/author-guide/journal-policies was read on 2026-10-15 with a plain download; 8 of its passages mention AI.

## Selection profile

A missing field has not been researched; it does not mean the journal has no rule.

- **Validation requirements:** not researched.
- **What it declines or sends to another server:** not researched.
- **Study designs it excludes:** not researched.
- **Open science and open source:** not researched.
- **Editorial profile:** not researched.
- **Review times:**
  - Measure 1:
    - metric: submission-to-first-decision (desk-inclusive)
    - days: 8
    - statistic: median
    - population: articles not selected for peer review only
    - period: 2025
    - source: https://elifesciences.org/inside-elife/7da92a51/the-elife-model-three-year-update
    - read on: 2026-11-15
    - kind of evidence: official statistic
  - Measure 2:
    - metric: first-decision-after-review
    - days: 69.5
    - statistic: median (interquartile range 57-101, n=40)
    - n: 40
    - iqr: 57, 101
    - counts: days from the day eLife sent the preprint for review to the first decision that carried the referee reports, in eLife's docmaps; eLife publishes no submission date, so the days before it decided to review (about a week) are not counted, and the reviews are dated when posted, a few days after the authors had them
    - population: Reviewed Preprints (version 1) in genetics-genomics, computational-systems-biology, evolutionary-biology
    - period: first decisions 2026-08-17 to 2026-11-13
    - source: https://data-hub-api.elifesciences.org/enhanced-preprints/docmaps/v2/by-publisher/elife/get-by-manuscript-id?manuscript_id={id}
    - read on: 2026-11-15
    - kind of evidence: inference from a stated sample
  - Measure 3:
    - metric: reviewed-preprint posting
    - days: 96
    - statistic: median
    - population: submissions sent for review and published as Reviewed Preprints (with eLife Assessment and Public Reviews)
    - period: 2025
    - source: https://elifesciences.org/inside-elife/7da92a51/the-elife-model-three-year-update
    - read on: 2026-11-15
    - kind of evidence: official statistic
    - note: In a sample of 40 Reviewed Preprints (Genetics and Genomics, Evolutionary Biology, Computational and Systems Biology; v1 published 2026-08-18 to 2026-11-13), sent for review to Reviewed Preprint v1 took a median of 70 days (interquartile range 57-103); 38 of 40 within 150 days (eLife API and docmaps; speed/elife-rp.tsv).
- **Publication costs:** not researched.
- **What the journal asks its referees:** not researched.
- **Figure rules:** not researched.

Abbreviations: DOI, digital object identifier.
