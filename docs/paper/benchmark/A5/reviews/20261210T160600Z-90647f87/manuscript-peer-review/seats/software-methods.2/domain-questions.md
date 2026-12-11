# Your domain questions

Reviewer questions for your remit. They are prompts, not a checklist: skip a question that does not apply to this paper, and raise a concern only when resolving it could change a claim. Where a question suggests opening a link or looking up an identifier, work from the files in your workspace instead and say what you could not check.

# Domain module: software and methods

Questions for the `software-methods` seat, and for the reproducibility seat when the paper presents or
benchmarks software. They are reviewer questions, not a checklist: a thin README is a concern only when
a claim (usability, reproducibility, availability) depends on it.

## What the seat checks from the paper and its links

Work from the manuscript, its supplementary files and what its links show without installing anything.
Opening a public repository page or package index entry the paper links to, to read its README, licence
and release list, is fine in either mode.

- **Documentation.** Is there enough to use the tool for the paper's stated purpose: installation,
  inputs and outputs, parameters with defaults, a worked example?
- **Installability.** Through which route (PyPI, Bioconda, CRAN or Bioconductor, a container image, a
  web service)? Are dependencies pinned or bounded? Which operating systems are claimed, and is that
  claim tested? A platform list in an availability statement is optional (polish) unless a headline
  claim depends on it.
- **Tests.** Is there a test suite and test data with expected outputs? Is it run automatically?
- **Licence.** Is a licence stated in the paper and in the repository, and do they agree? Is it an
  open licence if the paper says "open source"? Data and model weights may carry separate terms.
- **Versioned archive.** Is the exact version described in the paper archived (a Zenodo or Software
  Heritage record, a tagged release) and named in the paper? A moving branch cannot reproduce a table.
- **Comparison with existing tools.** Which tools were compared and why those? Is the obvious comparator
  present? Same inputs, versions stated, defaults or tuning applied equally (the authors' own tool tuned
  while others run on defaults is an unfair comparison), runtime and memory measured on the same
  hardware with the hardware stated? Is the simplest approach that could do the job among them? When it
  comes close, the method's added complexity needs a reason.
- **Ablations.** Does each ablation answer its own question (which component matters, where the method
  breaks), or do many conditions repeat one comparison against one competitor? A long table of the second
  kind does not replace a missing simple baseline.
- **Test data.** Are the benchmark data public, versioned and of a realistic size and type? Synthetic
  data alone cannot support claims about real data.
- **Claims about use.** "Scalable", "fast", "user-friendly", "easy to install": each needs a
  measurement, a comparison or a user study, or should be stated more narrowly.
- **Maintenance.** Who maintains it and how users report problems, when the paper invites adoption.

## What the seat does not demand

- A graphical interface, a particular language or framework, or support for every platform, unless the
  paper claims it.
- Comparison with every tool in the field. The comparators a referee will expect are the widely used
  ones for the same task and any the paper claims to beat.
- Superiority, when the contribution is something else (speed, transparency, a new data type).

# Domain module: AI systems

Questions a referee asks when the paper's tool or method runs a large language model, an agent or
another AI system as part of what it delivers. They are prompts for the seats that load this module,
not a checklist: skip what does not apply, and raise a concern only when it passes the
claim-consequence gate.

## Baseline without the tool

- Is the same task done without the tool and scored the same way: the model alone (no tools, no
  retrieval, the same prompt), a simple script or an existing tool, and a person where the claim is
  about saving expert time? Without one, a score shows what the system produces, not what the tool
  adds.
- When the paper credits a component (retrieval, a validator, a tool call) for the result, is there a
  comparison with that component removed, or should the credit be stated more narrowly?

## Errors and hallucinations, with denominators

- Is each error class counted with its denominator and sampling: fabricated identifiers or citations,
  wrong values, statements the cited source does not support, omissions? "Few errors" without "of how
  many items, chosen how" cannot be judged.
- Are errors counted before and after the tool's own checks, so the checks' contribution is visible?
- A provenance audit (do the cited sources exist) is not a hallucination rate (do the sources say what
  the output says). Which one did the paper measure?
- Who built the reference the outputs are scored against, and was it built independently of the
  system's developers and held out from prompt tuning? Was scoring blinded to which system produced
  the output? How many curators, and how far did they agree?

## Curator correction burden

- When people review the system's drafts before use, what share of outputs needed correction, how much
  was changed (rows edited, values overridden, items rejected) and how long did review take? A
  correct-after-review result says little about the system without this.
- Does the output work for its purpose downstream (a generated module annotates correctly, generated
  code runs on the stated inputs), or was only its format validated?

## Prompt injection and untrusted input

- The system reads content it does not control (papers, web pages, user files, tool outputs). Can that
  content instruct it? Is the behaviour under adversarial input described or tested?
- Which actions can the system take without a person confirming (writing files, publishing, deleting,
  registry or account actions), and with whose permissions? A claim of safety or "human in the loop"
  needs the boundary stated.

## Models, versions and reproducibility

- Are the model names, versions or snapshot dates, providers, decoding settings (temperature, seed
  where available) and the prompts released, so that the evaluation can be repeated?
- How much do results vary between runs of the same model? A claim that the tool works "with any
  assistant" or across hosts needs results from more than one model; otherwise it is a claim about the
  model tested.
- Could test items, or the papers they come from, be in the model's training data? The contamination
  channels are listed in
  ai-science-design.md.

## Cost

- Tokens or API cost, wall time and hardware per item or per run, when the paper claims the tool saves
  time or money, or invites adoption.

## Conclusions that no evaluation scores

- Which outputs are free text (conclusions, summaries, interpretations, recommendations) that no
  metric in the paper measures? Claims about their quality then rest on examples alone.
- Can a user tell what came from a cited source from what the model inferred? When outputs make
  statements about health, load human-data-and-clinical.md as well.

## What the seat does not demand

- Every model on the market, or closed models the authors cannot access or afford; the comparators a
  referee will expect are the model without the tool and the obvious non-AI route.
- A user study when no claim is about users, or a fixed number of runs, raters or ablations as a
  package: ask for what a claim needs.
- "AI-generated" as a defect in itself. The question is whether the outputs are measured.

## Handing over

- Disclosure of AI use in writing the paper: manuscript-journal-adapt.
- Reporting guidelines for AI evaluations (TRIPOD-LLM, TRIPOD+AI, REFORMS and others): route the gap
  to manuscript-reporting-check; raise it here only when the missing item stops a claim from being
  judged.
- Data protection when the system sends user data to a model provider: manuscript-policy-fit.
