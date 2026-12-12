# Privacy

manuscript-skills is a set of instructions and scripts that run on your own computer, inside the AI coding agent you
already use ([Claude Code](https://claude.com/claude-code) or [Codex](https://openai.com/codex/)). Its makers, DNA Seq,
run no server for it and receive nothing from it: no account, no telemetry, no usage statistics.

## Where your manuscript goes

- **To the AI model your agent already uses.** The agent reads your files to do the work you ask for, under that
  agent's own terms and privacy policy.
- **To another AI model, only when you ask.** The referee and reader panels can also run on other command-line agents
  you have installed ([manuscript-other-models](skills/manuscript-other-models/SKILL.md)); each then gets the text under
  its own provider's terms.
- **To a hosted AI-text detector, only when you ask.** The prose stage's `aiornot` detector sends the text to the
  [AI or Not](https://www.aiornot.com) service, and only with `--allow-remote` and your own API key. The other
  detectors run locally.
- **To Google Drive, only when you set it up.** Rounds with co-authors read and write Google Docs through your own
  rclone remote, a synced folder, or your agent's Google connector.

Nothing else leaves your computer with the manuscript's text in it.

## What the checks look up online

Some checks query public scholarly services with identifiers and search terms, never the manuscript itself: a
reference's DOI, PubMed ID or title; an accession number or a repository address; a journal's name; a topic searched
for related literature. The services include [Crossref](https://www.crossref.org), [DataCite](https://datacite.org),
[Europe PMC](https://europepmc.org), [NCBI](https://www.ncbi.nlm.nih.gov), [arXiv](https://arxiv.org),
[bioRxiv](https://www.biorxiv.org), journal and data-repository pages, and package registries. Their own terms apply to
those requests. A check that cannot go online says what it could not check.

## What stays on your computer

Each run writes its results, the dashboard and the corrected version into a folder beside your manuscript. Settings
are kept in `.manuscript-skills.yaml` in your project and in your user configuration folder. Delete them whenever you
like.

## Contact

Questions about privacy: open an issue at https://github.com/dna-seq/manuscript-skills/issues. Security problems: see
[SECURITY.md](SECURITY.md).
