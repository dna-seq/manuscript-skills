# Decisions

What was decided about how this repository is worked, each with the alternative it rejected, newest last.
A decision about what a skill does is in that skill's `SKILL.md` and in `AGENTS.md`; this file holds the
ones that are about the work itself.

## D1 — The repository runs seats: one, the lead (2026-11-18)

The maintainer adopted the seats kit (agent-seat-blueprints) with `/seats:onboard`. Their words: "seat must
be on the server", and "make lead seat, it is enough so far".

- **One seat, `lead`** (`docs/seats/LEAD.md`). Rejected for now: a second seat for the plugin's outside
  users and what it depends on (the kit's `correspondence`), which is added when reports arrive as issues.
- **It runs on the always-on server**, not on a laptop.
- **The seat files are tracked** (`.blueprints.toml`, `docs/seats/`), as in the organisation's other
  repositories. Rejected: an untracked overlay, which would keep them out of every other clone and out of
  what a user installs; the files are small and say nothing private. The kit's version stays pinned in each
  machine's own settings, never in this repository.
- **The lead pushes its own `build/` and `fix/` branches and opens pull requests; `main` is the
  maintainer's merge**, since a release pushed to `main` reaches every user through the catalogue.
  Rejected: commit only (every branch would wait for a hand push), and pushing releases itself (a faulty
  release would ship before the maintainer saw it).
- **The team file is on the organisation's desk**, not here: the repository is public. The maintainer is
  its owner; the organisation's other people stand as the desk gives those who join.

The second, third and fourth were the wizard's defaults, taken when the maintainer answered only the
first; each is changed by one pull request.

## D2 — The lead pushes to `main` itself (2026-11-19)

Amends D1's grant. The maintainer, after two pull requests waited for their merge: "can you fucking push to main
instead of harassing me on merging your pr-s?". The lead merges its own branches into `main` and pushes, releases
included, once the whole suite passes, and reads the catalogue's pin workflow after a release. Rejected: a pull
request per change, which put a merge on the maintainer for every item. A pull request is opened only when they
ask for one or another person should review.

## D3 — No run of the plugin's skills without the maintainer's word (2026-11-19)

Relayed by the desk's secretary to every lead: no seat starts a run of this plugin's skills on a real paper (review
panels, improve, the dashboard, runs on other models) unless the maintainer asked for that run in their own words or
said yes when asked; "manuscript skills is super token consuming". The lead builds and tests on fixtures. Rejected:
trying a feature on a real paper unasked.

## D4 — Push to `main` without approvals, branches only for experiments (2026-12-03)

Confirms D2, relayed by the secretary: "for my repos the lead must push directly to main without approvals unless it
is experimental branch to compare with alternative implementations". Rejected: a branch or pull request for ordinary
work.

## D5 — The first real case of manuscript-write is a paper on this plugin, in interview mode (2026-12-08)

The maintainer answered "Yes" to desk #131, option 1: the writing skill runs on this repository, the authors choosing
the story. Then (648071825, 648073741): "we have to collect some papers for evaluation and get at lear one run before
we run the story", since reviewers will compare with real review rounds and retractions and "prompt-limited knowledge
can't be trusted". Rejected: drafting a story with no evaluation beyond our own papers.

## D6 — The paper's story: the software, with the benchmark as its evaluation (2026-12-08)

Desk #157, option 1: "I think 1 is optimal for the story" (648200157). Story S5 in `docs/paper/stories.yaml` joins
the plugin's design (S2) with the benchmark on open-review and retracted papers (S4). Rejected: the benchmark paper
alone (the plugin's design reduced to a methods section) and the software paper alone (no evaluation beyond our own
papers).

## D7 — The benchmark runs wait for an account's weekly reset (2026-12-08)

"I think we should wait until friday when at least one of our accounts will reset, otherwise we will burn week
limits" (648201321). The runs and the draft are RM8, waiting until 2026-12-11; the quota is checked before the first.
Rejected: starting them now, on an account at 98 % of its week.

## D8 — The benchmark runs start now, each followed by a retro and fixes (2026-12-10)

In this session: "I think I switched account and have credits, do the benchmarks, after each run use retrospective
skill and update the plugin skills". Each run is fresh ("Each run should be fresh without knowing previos context"),
each miss against the referees is sorted into the referee's taste or a check the skills lack ("check what our of
reviwers fededback we missed and seee if it is just human tastes or our mistake"), and the skills lose their history:
"do not do changelog like content inside skills, we have repo for code revisions, so cut all 'after decison on xxxx we
do yyy' if such phrases exist than also make things in order". Supersedes D7's wait. Rejected: waiting for Friday.

## D9 — Fixes from a benchmark retro are general (2026-12-10)

"when based on our benchmark-lead retrospective you add fixes the fixes must be not very narrow (just to make papers
reviwer valid concerns pass) but geenric enough to catch similar mistakes in other papers". Each fix names a class
of mistake, with examples from more than one field; manuscript-retro's SKILL.md says so. Rejected: a check written
around the one paper's case.

## D10 — A field practitioner on the default referee panel (2026-12-10)

Asked which archetype the benchmark shows missing, the lead proposed a referee who works in the paper's own field;
Anton: "I think practiotioner is good archetype". He named no placement, so the stated default holds: the
practitioner replaces the champion in the default three seats, the champion stays in the five-seat panel, and a
literature search on the paper's topic is put in the practitioner's workspace. Rejected: a fourth default seat
(a third more tokens per panel) and the practitioner only on request (the misses would stay).

## D11 — Argument maps as an experiment on a branch (2026-12-10)

"I wonder if (for the same of experiment) we can also generate the argumentation trees for papers to see if we have
issues or conflcing evidence,, treat is as experiments that can fail, do not aupdate main yet", and: "it can
optionaly visualize the graph. Also, make sure it is not shallow one-depth gragh if graph structure is irregular or
twoo shallow it can be a sign that something is wrong". Built on `experiment/argument-trees` (the skill
manuscript-argument-map, a structural checker with shape flags, a Mermaid graph); the pass mark is set in that
branch's `docs/argument-map-experiment.md` before any run. Rejected: merging before the experiment is judged.

## D12 — A run the Opus safeguard stops is rerun on Fable (2026-12-10)

"if A1 fails on say opus 5.5 safeguard bullshit, rerun on fable 6.2". The account's Fable is Fable 5.2
(`claude-fable-5-2`), used for it. Any benchmark run or argument map that Opus 5.5's safeguards stop is rerun
fresh on Fable, its referee seats too (`models.py run claude --model claude-fable-5-2`), and its score says the
model, so the Fable runs are a marked arm. Rejected: dropping biology papers, or recording the stop as the result.

## D13 — The argument map joins main if it adds catches without regressions (2026-12-11)

"so if it allows to catch more reviwer points and does not cause regressions I assume it must be integrated into
main?" The test is against the current panel (with the practitioner), not the one the experiment first beat: maps of
A4 and A5 checked against the points those runs still miss or catch partly. It merges when it catches at least one
of them, the full suite passes, its flags stay under half noise, and the referees stay independent (the map's flags
go to adjudication, never to a seat). Rejected: merging on the first result, which was measured against the older
panel.

## D14 — The lead runs manuscript-improve on the plugin paper itself, without asking (2026-12-22)

Anton, in `#manuscript-skills > state`, after the lead asked on the desk whether to run it: "so why the fuck you cannot
do iit yourself?" and "we have double quota for this two weekends, so I you can freely run manuscript improve when
needed. Just as it takes 1 hour do not run it too often". The lead may start a full improve run on the plugin's own
paper (`docs/paper/draft.md`, public) whenever a fix needs a whole run's numbers or a release needs checking. It does not ask
first, and it does not run the workflow more often than the work needs. Runs on other seats' papers still need their
owner's word. Rejected: asking on the desk before each run, which left the fixes waiting on him.

## D15 — Two more benchmark papers, both with a revised version, run after the weekly reset (2026-12-26)

Asked in `#manuscript-skills > human decisions` whether to run the plugin on two more eLife papers (A7, mitochondrial DNA
variants and telomere length; A8, gene expression programs in long-lived mutants), with the options yes now, yes after
Monday, or no, and "after Monday" as the lead's pick, Anton: "Ok". Read as the lead's pick: both run after the weekly quota
resets on Monday 2026-12-28 at 10:00. The ten papers referees rejected (`docs/paper/benchmark/resisted.md`) were not in that
question and still wait for his word. Rejected: running now, at 80 % of the week's quota.
