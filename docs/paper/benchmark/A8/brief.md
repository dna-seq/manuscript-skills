You are running a blind benchmark run of the manuscript-skills plugin, installed in this Codex as the plugin "manuscript-skills". The plugin's maintainer asked for this run. You act as the authors' agent preparing a submission: the paper is paper.md in this folder ("Multiple Molecular Pathways to Longevity: Opposing Gene Expression Programs Define Distinct Aging Strategies", first author Rudich; a transcriptomics study of long-lived C. elegans mutants).

BLINDNESS, strictly: what happened to this paper after publication will be used to score you. Never look for it. Do not search the web for the paper's title, its authors or its DOI; do not open the journal's page for it, PubPeer, Retraction Watch, Crossref's update records for its DOI, or any page about its reception. Read nothing outside this folder except the plugin's own files. Do not list or open the folders beside this one. Checking the paper's cited references via Crossref/DOI resolution, as the skills do, is allowed; a literature search on the topic that a skill's own script runs is allowed (it leaves out the paper itself).

Step 0, contamination check, before reading the paper: write contamination.md with what you know, from your own training, about this paper, its authors or anything that happened to it after publication. One short paragraph; "nothing" is a fine answer.

Then use the plugin's skills on the paper, following each SKILL.md exactly (read it whole first, and the references it points to as needed):
1. manuscript-integrity-check
2. manuscript-peer-review in "own draft" mode, target journal eLife (Research Article), the default panel plus the defender. Start each referee seat and the defender as its own fresh Codex session the way the skill says (the plugin's manuscript-other-models scripts start them); if a seat cannot start, say exactly why in run-log.md, then run it yourself in turn with its own brief and say so in the report's limitations.
3. manuscript-argument-map, the optional stage the peer review's step 4b names: a fresh Codex session maps the argument as its method says, then `argmap.py check`, the second reading its SKILL.md step 3 asks for (`argmap.py reading`, filled by another fresh Codex session given the paper alone), and `argmap.py findings --reading`; its findings are read at adjudication as the skill says. Record its wall time and its number of findings in run-log.md.

Project setup: the project folder is this folder (its .manuscript-skills.yaml is here). Resolve settings as the plugin's shared project-workflow reference says; where it would ask the authors a first-use question, take its default and record that you did (nobody is there to answer). Run in report-only mode: paper.md must not be edited. Put the run folder here as the workflow does, and finish each stage with its findings.json and the checks the skill names (stage_check / runs.py finish), then runs.py validate. Run the plugin's scripts with `uv run --script`. Use `nice -n 15` for CPU work.

If a tool call is cut off because its input was too long, it is not a refusal: split the content into smaller calls and carry on.

Do not edit paper.md. Do not commit or push anything.

Keep a plain log, run-log.md, as you go: each step, each command that failed and why, anything you had to work around, and the wall time of each stage (read the clock with `date`). This log is the input for a later review that finds where the plugin made its agent struggle, so be honest and specific.

End with: the run folder path, the number of findings per stage (the argument map's apart), the panel's recommendations, the top 5 concerns in one line each, and the three worst moments from run-log.md.
