# What manuscript-skills holds (at 6762e17)

39 tables, 123 data and log files, 24 figures, 125 scripts and notebooks, 177 notes and drafts.

## Results tables

| File | Shape | Written by | Last changed |
|---|---|---|---|
| `evals/fixtures/manuscript-figures/clean/data/runtime.csv` | 15 rows; tool, run, seconds | `evals/fixtures/manuscript-figures/clean/code/plot_runtime.py`, `evals/fixtures/manuscript-figures/seeded/code/plot_runtime.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/seeded/data/runtime.csv` | 15 rows; tool, run, seconds | `evals/fixtures/manuscript-figures/clean/code/plot_runtime.py`, `evals/fixtures/manuscript-figures/seeded/code/plot_runtime.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-write/repo/results/blood/gaps.csv` | 2 rows; group, n, gap_sd, ci_low, ci_high | `evals/fixtures/manuscript-write/repo/scripts/gaps.py`, `tests/test_write.py` | 2026-12-02 ae5a207 |
| `evals/fixtures/manuscript-write/repo/results/clock_mae.tsv` | 2 rows; model, test_mae_years, train_mae_years | `evals/fixtures/manuscript-write/repo/scripts/clock.py`, `tests/test_write.py` | 2026-12-02 ae5a207 |
| `evals/fixtures/manuscript-write/repo/results/cortex/gaps.csv` | 2 rows; group, n, gap_sd, ci_low, ci_high | `evals/fixtures/manuscript-write/repo/scripts/gaps.py`, `tests/test_write.py` | 2026-12-02 ae5a207 |
| `evals/results/2026-10-19-real-manuscripts/paper2/manuscript.journal-ladder-above5.csv` | 1 rows; ladder, rung, chosen_rung, key, name, fits, fits_reason, first_decision_days … | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/manuscript.journal-ladder.csv` | 2 rows; ladder, rung, chosen_rung, key, name, fits, fits_reason, first_decision_days … | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/manuscript.preprint-ladder.csv` | 2 rows; ladder, rung, chosen_rung, key, name, fits, fits_reason, first_decision_days … | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/preparation-scores.csv` | 3 rows; preparation_run, rsid_recall, recovered_pairs, expected_pairs, pair_recall, decoy_rate, citation_recall, citation_identity_accuracy … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/frequencies.csv` | 11 rows; variant_key, rsid, chrom, start, ref, alt, genome_build, population … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/gene_metrics.csv` | 1 rows; gene, gene_id, transcript, mane_select, pli, loeuf, oe_lof, oe_lof_lower … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/gwas_effects.csv` | 1 rows; association_id, variant_key, rsid, effect_allele, effect_size, effect_measure, effect_unit, effect_direction … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/licensing.csv` | 7 rows; source, layer, license, license_url, license_sha256, attribution, notice, share_alike … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/literature.csv` | 2 rows; pmid, doi, pmcid, exists, is_open_access, license, share_alike, commercial_use … | `skills/manuscript-deslop/scripts/style_profile.py`, `skills/manuscript-improve/scripts/revise.py`, `skills/manuscript-integrity-check/scripts/hygiene.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/resolution.csv` | 1 rows; variant_key, rsid, chrom, start, ref, alts, genome_build, locus_index … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-coauthors/scripts/comments.py`, `skills/manuscript-dashboard/scripts/collect.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/studies.csv` | 2 rows; rsid, chrom, start, ref, pmid, population, p_value, conclusion … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/variants.csv` | 3 rows; rsid, chrom, start, ref, alts, genotype, weight, state … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-prose-edit/scripts/guard.py`, `skills/manuscript-reviewer-response/scripts/check_response.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/frequencies.csv` | 11 rows; variant_key, rsid, chrom, start, ref, alt, genome_build, population … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/gene_metrics.csv` | 1 rows; gene, gene_id, transcript, mane_select, pli, loeuf, oe_lof, oe_lof_lower … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/gwas_effects.csv` | 1 rows; association_id, variant_key, rsid, effect_allele, effect_size, effect_measure, effect_unit, effect_direction … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/licensing.csv` | 12 rows; source, layer, license, license_url, license_sha256, attribution, notice, share_alike … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/literature.csv` | 2 rows; pmid, doi, pmcid, exists, is_open_access, license, share_alike, commercial_use … | `skills/manuscript-deslop/scripts/style_profile.py`, `skills/manuscript-improve/scripts/revise.py`, `skills/manuscript-integrity-check/scripts/hygiene.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/resolution.csv` | 1 rows; variant_key, rsid, chrom, start, ref, alts, genome_build, locus_index … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-coauthors/scripts/comments.py`, `skills/manuscript-dashboard/scripts/collect.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/studies.csv` | 2 rows; rsid, chrom, start, ref, pmid, population, p_value, conclusion … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/variants.csv` | 1 rows; rsid, chrom, start, ref, alts, genotype, weight, state … | `evals/fixtures/manuscript-mark-people/make-repo.sh`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/frequencies.csv` | 11 rows; variant_key, rsid, chrom, start, ref, alt, genome_build, population … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/gene_metrics.csv` | 1 rows; gene, gene_id, transcript, mane_select, pli, loeuf, oe_lof, oe_lof_lower … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/gwas_effects.csv` | 1 rows; association_id, variant_key, rsid, effect_allele, effect_size, effect_measure, effect_unit, effect_direction … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/licensing.csv` | 7 rows; source, layer, license, license_url, license_sha256, attribution, notice, share_alike … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/literature.csv` | 1 rows; pmid, doi, pmcid, exists, is_open_access, license, share_alike, commercial_use … | `skills/manuscript-deslop/scripts/style_profile.py`, `skills/manuscript-integrity-check/scripts/hygiene.py`, `skills/manuscript-integrity-check/scripts/number_check.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/resolution.csv` | 1 rows; variant_key, rsid, chrom, start, ref, alts, genome_build, locus_index … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-coauthors/scripts/comments.py`, `skills/manuscript-dashboard/scripts/collect.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/studies.csv` | 1 rows; rsid, chrom, start, ref, pmid, population, p_value, conclusion … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/variants.csv` | 1 rows; rsid, chrom, start, ref, alts, genotype, weight, state … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-prose-edit/scripts/guard.py`, `skills/manuscript-reviewer-response/scripts/check_response.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/licensing.csv` | 8 rows; source, layer, license, license_url, license_sha256, attribution, notice, share_alike … | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/literature.csv` | 2 rows; pmid, doi, pmcid, exists, is_open_access, license, share_alike, commercial_use … | `skills/manuscript-deslop/scripts/style_profile.py`, `skills/manuscript-improve/scripts/revise.py`, `skills/manuscript-integrity-check/scripts/hygiene.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/resolution.csv` | 1 rows; variant_key, rsid, chrom, start, ref, alts, genome_build, locus_index … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-coauthors/scripts/comments.py`, `skills/manuscript-dashboard/scripts/collect.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/studies.csv` | 2 rows; rsid, chrom, start, ref, pmid, population, p_value, conclusion … | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/variants.csv` | 3 rows; rsid, chrom, start, ref, alts, genotype, weight, state … | `evals/fixtures/manuscript-mark-people/make-repo.sh`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py` | 2026-10-19 199464a |
| `skills/manuscript-integrity-check/references/kobak_2024_style_words.csv` | 379 rows; word, part_of_speech, r, delta | `skills/manuscript-deslop/scripts/style_profile.py`, `skills/manuscript-integrity-check/scripts/scan.py` | 2026-10-15 b59f539 |

## Data and logs

| File | Shape | Written by | Last changed |
|---|---|---|---|
| `.claude-plugin/marketplace.json` | keys: $schema, name, owner, description, plugins | `skills/manuscript-reporting-check/scripts/check_availability.py` | 2026-10-18 cb456ab |
| `.claude-plugin/plugin.json` | keys: $schema, name, displayName, version, description, author, homepage, repository | `skills/manuscript-integrity-check/scripts/runs.py`, `skills/manuscript-journal-adapt/scripts/ai_use.py`, `tests/test_citation.py` | 2026-12-02 041aa1c |
| `.codex-plugin/plugin.json` | keys: name, version, description, author, homepage, repository, license, keywords | `tests/test_citation.py` | 2026-12-02 041aa1c |
| `evals/fixtures/manuscript-dashboard/reader-review.json` | keys: schema_version, title, run_id, scope, coverage, findings, changes, limitations | `tests/test_dashboard.py` | 2026-10-22 74f554b |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_annovar.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_civic.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_gao_emnlp.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_pharmcat.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-19 b497802 |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_pubmind.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_sollis.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/recorded/crossref_tandy_connor.json` | keys: status, message-type, message | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-peer-review/adjudication/defence.json` | 6 rows; id, answer, defence_quote, location, remaining | `tests/test_peer_review.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-peer-review/adjudication/findings.json` | keys: findings, strengths | `skills/manuscript-dashboard/scripts/collect.py`, `skills/manuscript-dashboard/scripts/dashboard.py`, `skills/manuscript-dashboard/scripts/todo.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-peer-review/ladder/manuscript-record.yaml` |  | `skills/manuscript-dashboard/scripts/collect.py`, `skills/manuscript-journal-adapt/scripts/venues.py`, `tests/test_endofrun_0_19.py` | 2026-10-19 2d96786 |
| `evals/fixtures/manuscript-peer-review/manuscript-record.yaml` |  | `skills/manuscript-dashboard/scripts/collect.py`, `tests/test_endofrun_0_19.py`, `tests/test_evals.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/claims-clean.yaml` |  | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/claims-seeded.yaml` |  | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/biorxiv_empty.json` | keys: messages, collection | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_duncan.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_frontiers.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_li2012.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_pgs_preprint.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_pgs_published.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_sebastiani.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_sift.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/crossref_torkamani.json` | keys: _recorded, status, message | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/datacite_zenodo.json` | keys: _recorded, data | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/epmc_search_duncan.json` | keys: _recorded, hitCount, resultList | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/epmc_search_frontiers.json` | keys: _recorded, hitCount, resultList | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/epmc_search_pgs_preprint.json` | keys: _recorded, hitCount, resultList | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/epmc_search_pgs_published.json` | keys: _recorded, hitCount, resultList | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/epmc_search_sebastiani.json` | keys: _recorded, hitCount, resultList | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/epmc_search_torkamani.json` | keys: _recorded, hitCount, resultList | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/medrxiv_pgs.json` | keys: _recorded, messages, collection | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/recorded/pubmed_sift.json` | keys: _recorded, result | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/sources/cross2022.txt` |  | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/sources/duncan2019.txt` |  | `tests/test_reference_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/sources/lambert2020-medrxiv.txt` |  | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/decision-letter-wetlab.txt` |  | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/review-ledger-seeded.yaml` |  | `tests/test_evals.py`, `tests/test_reviewer_response.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/review-ledger.yaml` |  | `skills/manuscript-revision-marks/scripts/rev_marks.py`, `tests/test_evals.py`, `tests/test_reviewer_response.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/reviews-r1.txt` |  | `tests/test_reviewer_response.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/reviews-r2.txt` |  | `tests/test_reviewer_response.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-revision-marks/rev-marks.toml` |  | `skills/manuscript-coauthors/scripts/comments.py`, `skills/manuscript-coauthors/scripts/rounds.py`, `skills/manuscript-dashboard/scripts/dashboard.py` | 2026-10-18 3463f86 |
| `evals/fixtures/manuscript-story/manuscript-record.yaml` |  | `skills/manuscript-dashboard/scripts/collect.py`, `tests/test_endofrun_0_19.py` | 2026-10-19 4185d43 |
| `evals/fixtures/manuscript-write/repo/results/expression.json` | keys: tissue, spearman_rho, p_value, genes | `skills/manuscript-deslop/scripts/style_profile.py`, `skills/manuscript-integrity-check/scripts/scan.py`, `skills/manuscript-reporting-check/scripts/check_availability.py` | 2026-12-02 ae5a207 |
| `evals/manuscript-coauthors.yaml` |  | `tests/test_dashboard.py` | 2026-10-28 67fa36b |
| `evals/manuscript-dashboard.yaml` |  | `tests/test_contracts_0_19.py`, `tests/test_dashboard.py`, `tests/test_panels_0_19.py` | 2026-10-22 31e9ce0 |
| `evals/manuscript-deslop.yaml` |  | `tests/test_prose_edit.py`, `tests/test_scripts.py` | 2026-10-22 83dafb3 |
| `evals/manuscript-figures.yaml` |  | `tests/test_dashboard.py`, `tests/test_figures.py`, `tests/test_panels_0_19.py` | 2026-10-27 f505347 |
| `evals/manuscript-improve.yaml` |  | `tests/test_prose_edit.py`, `tests/test_scripts.py`, `tests/test_section_roles.py` | 2026-10-24 bc04fa9 |
| `evals/manuscript-integrity-check.yaml` |  | `tests/test_contracts_0_19.py`, `tests/test_dashboard.py`, `tests/test_integrity_check.py` | 2026-11-01 5435d94 |
| `evals/manuscript-journal-select.yaml` |  | `tests/test_dashboard.py`, `tests/test_scripts.py` | 2026-10-24 bc04fa9 |
| `evals/manuscript-mark-people.yaml` |  | `tests/test_mark_people.py` | 2026-10-24 bc04fa9 |
| `evals/manuscript-other-models.yaml` |  | `evals/plugin_eval.py`, `tests/test_panels_0_19.py`, `tests/test_peer_review.py` | 2026-10-24 2be197d |
| `evals/manuscript-peer-review.yaml` |  | `tests/test_dashboard.py`, `tests/test_evals.py`, `tests/test_figures.py` | 2026-10-24 c3c2dae |
| `evals/manuscript-project-runs.yaml` |  | — | 2026-10-26 a78ddbe |
| `evals/manuscript-prose-edit.yaml` |  | `tests/test_comprehension.py`, `tests/test_dashboard.py`, `tests/test_guard_only_summary.py` | 2026-11-01 422e844 |
| `evals/manuscript-reference-check.yaml` |  | `tests/test_dashboard.py`, `tests/test_reference_check.py` | 2026-10-24 c3c2dae |
| `evals/manuscript-reporting-check.yaml` |  | `tests/test_integrity_check.py`, `tests/test_peer_review.py`, `tests/test_reporting_check.py` | 2026-10-24 c3c2dae |
| `evals/manuscript-reviewer-response.yaml` |  | `tests/test_evals.py`, `tests/test_reviewer_response.py`, `tests/test_scripts.py` | 2026-10-24 c3c2dae |
| `evals/manuscript-revision-marks.yaml` |  | `skills/manuscript-coauthors/scripts/comments.py`, `skills/manuscript-coauthors/scripts/rounds.py`, `skills/manuscript-dashboard/scripts/collect.py` | 2026-10-26 53b03e9 |
| `evals/manuscript-story.yaml` |  | `tests/test_comprehension.py`, `tests/test_contracts_0_19.py`, `tests/test_dashboard.py` | 2026-11-01 b30ccb0 |
| `evals/manuscript-write.yaml` |  | `tests/test_write.py` | 2026-12-02 ae5a207 |
| `evals/results/2026-10-19-real-manuscripts/evidence-index.json` | keys: plugin_version, real_manuscripts, runs, retained_outputs | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/commands/0004.stdout.txt` |  | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/manuscript.record.yaml` |  | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0001.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0001.stdout.txt` |  | `tests/test_project_runs.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0002.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0002.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0003.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0003.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0004.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0004.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0005.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0005.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0006.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0006.stdout.txt` |  | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0007.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0007.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0008.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0008.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0009.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0009.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0010.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0010.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0011.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0011.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0012.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0012.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0013.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0013.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0014.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0014.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0015.stderr.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/commands/0015.stdout.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/finding.after.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/finding.before.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/provenance.json` | keys: repository, checkout, historical_round, interpretation, raw_later_round, historical_archive_path, historical_archive_exists_here, searched_roots | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py`, `skills/manuscript-journal-adapt/scripts/letter.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/round-completed.git-show.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/round-introduced.git-show.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/metadata.json` | keys: schema_version, name, trait, description, expected_spec, scored_tables, source_references, provenance | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-integrity-check/scripts/hygiene.py`, `skills/manuscript-integrity-check/scripts/scan.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/prompt.txt` |  | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/module_spec.yaml` |  | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/provenance.json` | keys: generator, items | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-journal-adapt/scripts/letter.py`, `skills/manuscript-journal-adapt/scripts/venues.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/verification.json` | keys: module_hash, signature, difficulty, nonce, producer, produced_at, closure, records | `skills/manuscript-integrity-check/scripts/scan.py`, `skills/manuscript-journal-adapt/scripts/policy_watch.py`, `skills/manuscript-reporting-check/scripts/guidelines.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/module_spec.yaml` |  | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/provenance.json` | keys: generator, items | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py`, `skills/manuscript-journal-adapt/scripts/letter.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/verification.json` | keys: module_hash, signature, difficulty, nonce, producer, produced_at, closure, records | `skills/manuscript-integrity-check/scripts/scan.py`, `skills/manuscript-journal-adapt/scripts/policy_watch.py`, `skills/manuscript-reporting-check/scripts/guidelines.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/module_spec.yaml` |  | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/provenance.json` | keys: generator, items | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `skills/manuscript-journal-adapt/scripts/letter.py`, `skills/manuscript-journal-adapt/scripts/venues.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/verification.json` | keys: module_hash, signature, difficulty, nonce, producer, produced_at, closure, records | `skills/manuscript-integrity-check/scripts/scan.py`, `skills/manuscript-reporting-check/scripts/guidelines.py`, `tests/test_endofrun_0_19.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/module_spec.yaml` |  | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/provenance.json` | keys: generator, items | `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py`, `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py`, `skills/manuscript-journal-adapt/scripts/letter.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/verification.json` | keys: module_hash, signature, difficulty, nonce, producer, produced_at, closure, records | `skills/manuscript-integrity-check/scripts/scan.py`, `skills/manuscript-journal-adapt/scripts/policy_watch.py`, `skills/manuscript-reporting-check/scripts/guidelines.py` | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/strategy.after.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/strategy.before.txt` |  | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/validation.json` | keys: valid, workflow_complete, problems, index | `skills/manuscript-integrity-check/scripts/runs.py`, `skills/manuscript-integrity-check/scripts/scan.py`, `skills/manuscript-journal-adapt/scripts/venues.py` | 2026-10-19 199464a |
| `hooks/modules.json` | keys: hooks, modules | `tests/test_progress_view.py` | 2026-10-27 c426b50 |
| `tests/fixtures/journal-speed/elife-112469-docmap.json` | keys: @context, type, id, created, updated, publisher, first-step, steps | `tests/test_journal_speed.py` | 2026-11-15 a8f24ad |
| `tests/fixtures/journal-speed/elife-113294-docmap.json` | keys: @context, type, id, created, updated, publisher, first-step, steps | — | 2026-11-15 a8f24ad |
| `tests/fixtures/journal-speed/elife-reviewed-preprints-page1.json` | keys: total, items | `tests/test_journal_speed.py` | 2026-11-15 a8f24ad |

## Figures

| File | Written by | Last changed |
|---|---|---|
| `docs/images/codex-add-marketplace.jpg` | — | 2026-10-25 36b4b30 |
| `docs/images/comparison.png` | `skills/manuscript-journal-adapt/scripts/venues.py`, `skills/manuscript-reporting-check/scripts/check_availability.py`, `skills/manuscript-story/scripts/reader_metrics.py` | 2026-10-28 87e7eac |
| `docs/images/dashboard-journals.png` | — | 2026-10-22 578fa40 |
| `docs/images/dashboard-manuscript.png` | — | 2026-10-22 578fa40 |
| `docs/images/dashboard-overview.png` | — | 2026-10-22 578fa40 |
| `docs/images/dashboard-reviewers.png` | — | 2026-10-22 578fa40 |
| `docs/images/dashboard-revised.png` | — | 2026-10-22 578fa40 |
| `evals/fixtures/manuscript-figures/clean/figures/figure-1-report.png` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/clean/figures/figure-2-runtime.png` | `evals/fixtures/manuscript-figures/clean/code/plot_runtime.py`, `evals/fixtures/manuscript-figures/seeded/code/plot_runtime.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/clean/figures/figure-3-memory.png` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/clean/figures/figure-s1-threads.png` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/devices/figures/memory.pdf` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-27 f505347 |
| `evals/fixtures/manuscript-figures/devices/figures/report.png` | `evals/fixtures/manuscript-figures/make-figures.py`, `tests/test_venue_effort.py` | 2026-10-27 f505347 |
| `evals/fixtures/manuscript-figures/devices/figures/runtime.pdf` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-27 f505347 |
| `evals/fixtures/manuscript-figures/devices/figures/threads.pdf` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-27 f505347 |
| `evals/fixtures/manuscript-figures/latex/figures/memory.pdf` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/latex/figures/runtime.pdf` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/latex/figures/threads.pdf` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/seeded/figures/figure-1-report.png` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/seeded/figures/figure-2-runtime.png` | `evals/fixtures/manuscript-figures/clean/code/plot_runtime.py`, `evals/fixtures/manuscript-figures/seeded/code/plot_runtime.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/seeded/figures/figure-3-threads.png` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/seeded/figures/figure-4-memory.png` | `evals/fixtures/manuscript-figures/make-figures.py` | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-integrity-check/clean/figures/report-layouts.jpg` | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/seeded/figures/report-layouts.jpg` | `tests/test_integrity_check.py` | 2026-10-16 b72c0fb |

## Notes and drafts

| File | Written by | Last changed |
|---|---|---|
| `AGENTS.md` | — | 2026-12-02 041aa1c |
| `CLAUDE.md` | — | 2026-10-28 67fa36b |
| `README.md` | — | 2026-12-02 041aa1c |
| `docs/google-drive-connector-test-results-2026-11-01.md` | — | 2026-11-01 a23e03e |
| `docs/rm5-manuscript-write.md` | — | 2026-12-02 ddbfcf1 |
| `docs/seats/LEAD_NOTES.md` | — | 2026-12-04 6762e17 |
| `evals/fixtures/manuscript-coauthors/paper-rounds/v0.5/A Paper (v0.5).docx` | — | 2026-10-28 67fa36b |
| `evals/fixtures/manuscript-coauthors/paper-rounds/v0.5/paper.md` | — | 2026-10-28 67fa36b |
| `evals/fixtures/manuscript-coauthors/paper-rounds/v0.6/paper.md` | — | 2026-10-28 67fa36b |
| `evals/fixtures/manuscript-figures/clean/paper.md` | — | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/devices/main.tex` | — | 2026-10-27 f505347 |
| `evals/fixtures/manuscript-figures/latex/main.tex` | — | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/latex/results.tex` | — | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/seeded/paper.md` | — | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/tables/paper.md` | — | 2026-10-22 0bf2188 |
| `evals/fixtures/manuscript-figures/tables/supplement.md` | — | 2026-10-22 0bf2188 |
| `evals/fixtures/manuscript-integrity-check/clean/main.tex` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/seeded/main.tex` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-integrity-check/software-paper-clean.md` | — | 2026-10-28 f213505 |
| `evals/fixtures/manuscript-integrity-check/software-paper-seeded.md` | — | 2026-10-28 f213505 |
| `evals/fixtures/manuscript-peer-review/clean.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-peer-review/seeded.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-prose-edit/decision-batching.md` | — | 2026-10-19 a9b7b9f |
| `evals/fixtures/manuscript-prose-edit/ecology-abstract.md` | — | 2026-10-19 a9b7b9f |
| `evals/fixtures/manuscript-prose-edit/edited-clean.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-prose-edit/edited-seeded.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-prose-edit/original.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-prose-edit/platform-abstract.md` | — | 2026-10-19 a9b7b9f |
| `evals/fixtures/manuscript-prose-edit/revised.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/clean.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/prior-work-concern.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/revision-reply.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reference-check/seeded.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reporting-check/anonymised-tool.tex` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reporting-check/clean-association.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reporting-check/seeded-association.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reporting-check/software-note.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/paper-v1.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/paper-v2-seeded.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/paper-v2.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/response-clean.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/response-letter.md` | — | 2026-10-24 c3c2dae |
| `evals/fixtures/manuscript-reviewer-response/response-seeded.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-reviewer-response/wetlab-paper.md` | — | 2026-10-16 b72c0fb |
| `evals/fixtures/manuscript-revision-marks/clean.md` | — | 2026-10-18 3463f86 |
| `evals/fixtures/manuscript-revision-marks/paper-round-1.md` | — | 2026-10-26 53b03e9 |
| `evals/fixtures/manuscript-revision-marks/seeded.md` | — | 2026-10-18 3463f86 |
| `evals/fixtures/manuscript-story/accreted.md` | — | 2026-10-19 4185d43 |
| `evals/fixtures/manuscript-story/lively.md` | — | 2026-10-19 4185d43 |
| `evals/fixtures/manuscript-story/outputs/report-excerpt.md` | — | 2026-10-19 4185d43 |
| `evals/fixtures/manuscript-story/outsider-clean.md` | — | 2026-11-01 422e844 |
| `evals/fixtures/manuscript-story/outsider-seeded.md` | — | 2026-11-01 422e844 |
| `evals/fixtures/manuscript-story/personal-genome-clean.md` | — | 2026-10-28 44e0e53 |
| `evals/fixtures/manuscript-story/personal-genome-first.md` | — | 2026-10-28 44e0e53 |
| `evals/fixtures/manuscript-story/personal-genome-seeded.md` | — | 2026-10-28 44e0e53 |
| `evals/fixtures/manuscript-write/repo/NOTES.md` | — | 2026-12-02 ae5a207 |
| `evals/results/2026-10-19-package-validation.md` | — | 2026-10-19 e6669eb |
| `evals/results/2026-10-19-project-runs-independent-review.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/README.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper1/metrics-before-after.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper1/reader-briefs.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper1/readers/informed-outsider.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper1/readers/potential-user.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper1/readers/skimmer.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper1/report.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/evidence/bmc-watcher-list-after-attribution-fix.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/evidence/failures-and-contradictions.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/evidence/policy-evidence.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/evidence/requirements-before-helper-fix.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/evidence/smoke-resolutions.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/manuscript.venue-requirements.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/readme-registration-failure.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/reference/README.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a/README.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/NOTES.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/a2/spec/README.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/assets/benchmarks/sirt6/runs/b/longevity_sirt6/README.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/docs/BENCHMARKING.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/docs/manuscript/claw-bio-inspired-benchmark.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/report.md` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/report-final.md` | — | 2026-10-19 ea0f119 |
| `evals/results/2026-10-22-improve-v0.3-blind.md` | — | 2026-10-22 317fcde |
| `evals/results/2026-10-24-other-models-v0.5.md` | — | 2026-10-24 d7a9065 |
| `evals/results/2026-10-25-improve-v0.3-0.24.md` | — | 2026-10-25 cab47b6 |
| `evals/results/2026-10-28-integrity-section-roles.md` | — | 2026-10-28 c4ccca4 |
| `evals/results/2026-10-28-story-introduction-turn.md` | — | 2026-10-28 44e0e53 |
| `skills/manuscript-coauthors/SKILL.md` | — | 2026-11-23 c9ba110 |
| `skills/manuscript-coauthors/references/google-docs-connectors.md` | — | 2026-11-02 6b508c6 |
| `skills/manuscript-dashboard/SKILL.md` | — | 2026-11-15 07b60f6 |
| `skills/manuscript-dashboard/references/data-contract.md` | — | 2026-11-20 8310b48 |
| `skills/manuscript-dashboard/references/stage-findings.md` | — | 2026-12-02 ae5a207 |
| `skills/manuscript-deslop/SKILL.md` | — | 2026-11-10 93f4be8 |
| `skills/manuscript-deslop/references/llm-smells.md` | — | 2026-11-10 93f4be8 |
| `skills/manuscript-deslop/references/reflection-mode.md` | — | 2026-10-24 8110959 |
| `skills/manuscript-figures/SKILL.md` | — | 2026-11-20 92ec802 |
| `skills/manuscript-figures/references/figure-review.md` | — | 2026-10-27 f505347 |
| `skills/manuscript-improve/SKILL.md` | — | 2026-12-02 8819592 |
| `skills/manuscript-improve/references/stage-brief.md` | — | 2026-11-15 4452f25 |
| `skills/manuscript-integrity-check/SKILL.md` | — | 2026-11-20 92ec802 |
| `skills/manuscript-integrity-check/references/ai-science-design.md` | — | 2026-10-19 923cc27 |
| `skills/manuscript-integrity-check/references/author-priorities.md` | — | 2026-10-27 34750ec |
| `skills/manuscript-integrity-check/references/claim-evidence.md` | — | 2026-10-19 0d72ccd |
| `skills/manuscript-integrity-check/references/disclosure-templates.md` | — | 2026-10-25 7423e9a |
| `skills/manuscript-integrity-check/references/journal-policies/elsevier.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/journal-policies/nature.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/journal-policies/open.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/journal-policies/oup.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/journal-policies/peers.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/journal-policies/springer.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/journal-policies/wiley.md` | — | 2026-10-16 78a0d6e |
| `skills/manuscript-integrity-check/references/manuscript-record.md` | — | 2026-10-28 85921cc |
| `skills/manuscript-integrity-check/references/notes-factcheck.md` | — | 2026-10-15 b59f539 |
| `skills/manuscript-integrity-check/references/number-checks.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-integrity-check/references/project-workflow.md` | — | 2026-11-19 142a8e0 |
| `skills/manuscript-integrity-check/references/publisher-policies.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-integrity-check/references/requirement-checkability.md` | — | 2026-10-19 923cc27 |
| `skills/manuscript-integrity-check/references/screening-signals.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-integrity-check/references/section-roles.md` | — | 2026-10-28 c4ccca4 |
| `skills/manuscript-integrity-check/references/submission-package.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-integrity-check/references/target-journals.md` | — | 2026-10-15 d3f9f7b |
| `skills/manuscript-integrity-check/references/venue-requirements.md` | — | 2026-10-19 b497802 |
| `skills/manuscript-integrity-check/references/venues-and-preprints.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-journal-adapt/SKILL.md` | — | 2026-11-20 92ec802 |
| `skills/manuscript-journal-adapt/references/letters.md` | — | 2026-11-20 8310b48 |
| `skills/manuscript-journal-adapt/references/policy-maintenance.md` | — | 2026-10-27 1839d6c |
| `skills/manuscript-journal-select/SKILL.md` | — | 2026-11-15 a8f24ad |
| `skills/manuscript-journal-select/references/interview.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-journal-select/references/selection-fields.md` | — | 2026-11-15 a8f24ad |
| `skills/manuscript-mark-people/SKILL.md` | — | 2026-11-01 2654915 |
| `skills/manuscript-other-models/SKILL.md` | — | 2026-10-28 019aed1 |
| `skills/manuscript-peer-review/SKILL.md` | — | 2026-11-01 083bf16 |
| `skills/manuscript-peer-review/references/adjudication.md` | — | 2026-10-27 a06f2d2 |
| `skills/manuscript-peer-review/references/domains/ai-systems.md` | — | 2026-10-16 b72c0fb |
| `skills/manuscript-peer-review/references/domains/genomics.md` | — | 2026-10-19 923cc27 |
| `skills/manuscript-peer-review/references/domains/human-data-and-clinical.md` | — | 2026-10-16 b72c0fb |
| `skills/manuscript-peer-review/references/domains/software-and-methods.md` | — | 2026-11-10 93f4be8 |
| `skills/manuscript-peer-review/references/finding-schema.md` | — | 2026-10-28 67fa36b |
| `skills/manuscript-peer-review/references/invited-referee.md` | — | 2026-10-19 ea0f119 |
| `skills/manuscript-peer-review/references/options.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-peer-review/references/output-format.md` | — | 2026-10-28 ca73757 |
| `skills/manuscript-peer-review/references/seats.md` | — | 2026-11-20 92ec802 |
| `skills/manuscript-policy-fit/SKILL.md` | — | 2026-11-20 92ec802 |
| `skills/manuscript-policy-fit/references/applicability.md` | — | 2026-10-15 d3f9f7b |
| `skills/manuscript-policy-fit/references/review-cases.md` | — | 2026-10-19 923cc27 |
| `skills/manuscript-policy-fit/references/venue-policies.md` | — | 2026-10-19 923cc27 |
| `skills/manuscript-policy-fit/references/wording-and-responses.md` | — | 2026-10-15 d3f9f7b |
| `skills/manuscript-prose-edit/SKILL.md` | — | 2026-11-20 92ec802 |
| `skills/manuscript-prose-edit/references/claim-ladders.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-prose-edit/references/detector-apis.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-prose-edit/references/detector-evidence.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-prose-edit/references/prose-edit-contract.md` | — | 2026-11-10 93f4be8 |
| `skills/manuscript-prose-edit/references/section-guide.md` | — | 2026-11-10 93f4be8 |
| `skills/manuscript-reference-check/SKILL.md` | — | 2026-10-28 be4371c |
| `skills/manuscript-reference-check/references/claim-support.md` | — | 2026-10-28 019aed1 |
| `skills/manuscript-reference-check/references/identity-checks.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reporting-check/SKILL.md` | — | 2026-10-27 33e5d22 |
| `skills/manuscript-reporting-check/references/availability.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reporting-check/references/guideline-selection.md` | — | 2026-10-19 923cc27 |
| `skills/manuscript-reporting-check/references/item-audit.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reporting-check/references/statistics-reporting.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reviewer-response/SKILL.md` | — | 2026-10-28 67fa36b |
| `skills/manuscript-reviewer-response/references/drafting.md` | — | 2026-10-24 8110959 |
| `skills/manuscript-reviewer-response/references/ledger.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reviewer-response/references/verification.md` | — | 2026-10-24 8110959 |
| `skills/manuscript-revision-marks/SKILL.md` | — | 2026-11-01 d0e72fa |
| `skills/manuscript-revision-marks/scripts/unreviewed-preamble.tex` | — | 2026-10-18 b714ac8 |
| `skills/manuscript-story/SKILL.md` | — | 2026-12-02 8819592 |
| `skills/manuscript-story/references/comparisons.md` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-story/references/reader-panel.md` | — | 2026-11-19 54f381b |
| `skills/manuscript-story/references/story-contract.md` | — | 2026-12-02 8819592 |
| `skills/manuscript-story/references/story-tests.md` | — | 2026-12-02 8819592 |
| `skills/manuscript-write/SKILL.md` | — | 2026-12-02 ddbfcf1 |
| `skills/manuscript-write/references/drafting.md` | — | 2026-12-02 ddbfcf1 |
| `skills/manuscript-write/references/stories.md` | — | 2026-12-02 ae5a207 |
| `tests/fixtures/letters/paper.md` | — | 2026-11-15 9842262 |
| `tests/fixtures/revision-changes/paper-v0.5.md` | — | 2026-10-26 53b03e9 |
| `tests/fixtures/revision-changes/paper-v0.6.md` | — | 2026-10-26 53b03e9 |

## Code

| File | Written by | Last changed |
|---|---|---|
| `evals/fixtures/manuscript-figures/clean/code/plot_runtime.py` | — | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-figures/make-figures.py` | — | 2026-10-27 f505347 |
| `evals/fixtures/manuscript-figures/seeded/code/plot_runtime.py` | — | 2026-10-22 a1249bf |
| `evals/fixtures/manuscript-mark-people/make-repo.sh` | — | 2026-10-18 7edf659 |
| `evals/fixtures/manuscript-write/repo/scripts/clock.py` | — | 2026-12-02 ae5a207 |
| `evals/fixtures/manuscript-write/repo/scripts/gaps.py` | — | 2026-12-02 ae5a207 |
| `evals/plugin_eval.py` | — | 2026-10-28 ca73757 |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/scripts/bench_score.py` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/source-bundle/src/just_module_creator/bench.py` | — | 2026-10-19 199464a |
| `evals/results/2026-10-19-real-manuscripts/paper2/provenance-follow-up/evidence/trace_provenance.py` | — | 2026-10-19 199464a |
| `evals/stage.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-coauthors/scripts/comments.py` | — | 2026-11-23 c9ba110 |
| `skills/manuscript-coauthors/scripts/rounds.py` | — | 2026-11-23 c9ba110 |
| `skills/manuscript-dashboard/scripts/collect.py` | — | 2026-11-20 8310b48 |
| `skills/manuscript-dashboard/scripts/dashboard.py` | — | 2026-11-20 8310b48 |
| `skills/manuscript-dashboard/scripts/export_changes.py` | — | 2026-11-01 6497d1f |
| `skills/manuscript-dashboard/scripts/export_docx.py` | — | 2026-11-15 177c67d |
| `skills/manuscript-dashboard/scripts/export_gdoc.py` | — | 2026-11-15 177c67d |
| `skills/manuscript-dashboard/scripts/stage_check.py` | — | 2026-11-19 142a8e0 |
| `skills/manuscript-dashboard/scripts/todo.py` | — | 2026-11-15 07b60f6 |
| `skills/manuscript-deslop/scripts/style_profile.py` | — | 2026-11-10 93f4be8 |
| `skills/manuscript-figures/scripts/figures.py` | — | 2026-11-15 4452f25 |
| `skills/manuscript-improve/scripts/recheck.py` | — | 2026-11-01 3615622 |
| `skills/manuscript-improve/scripts/revise.py` | — | 2026-12-02 041aa1c |
| `skills/manuscript-integrity-check/scripts/code_claims.py` | — | 2026-10-25 8055b09 |
| `skills/manuscript-integrity-check/scripts/hygiene.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-integrity-check/scripts/number_check.py` | — | 2026-11-01 9c6e7f2 |
| `skills/manuscript-integrity-check/scripts/precommit.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-integrity-check/scripts/project.py` | — | 2026-11-14 f6c2837 |
| `skills/manuscript-integrity-check/scripts/runs.py` | — | 2026-12-02 ae5a207 |
| `skills/manuscript-integrity-check/scripts/scan.py` | — | 2026-11-19 142a8e0 |
| `skills/manuscript-integrity-check/scripts/section_roles.py` | — | 2026-10-28 e7d7c69 |
| `skills/manuscript-integrity-check/scripts/settings.py` | — | 2026-10-27 33e5d22 |
| `skills/manuscript-journal-adapt/scripts/ai_use.py` | — | 2026-10-25 7423e9a |
| `skills/manuscript-journal-adapt/scripts/letter.py` | — | 2026-11-20 8310b48 |
| `skills/manuscript-journal-adapt/scripts/policy_watch.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-journal-adapt/scripts/venues.py` | — | 2026-11-15 a8f24ad |
| `skills/manuscript-journal-select/scripts/effort.py` | — | 2026-11-02 1c12171 |
| `skills/manuscript-journal-select/scripts/speed.py` | — | 2026-11-15 a8f24ad |
| `skills/manuscript-mark-people/scripts/people.py` | — | 2026-11-01 57d6609 |
| `skills/manuscript-other-models/scripts/models.py` | — | 2026-10-28 019aed1 |
| `skills/manuscript-peer-review/scripts/check_findings.py` | — | 2026-10-28 67fa36b |
| `skills/manuscript-peer-review/scripts/workspaces.py` | — | 2026-11-01 083bf16 |
| `skills/manuscript-prose-edit/scripts/detect.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-prose-edit/scripts/detector_setup.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-prose-edit/scripts/guard.py` | — | 2026-12-02 8819592 |
| `skills/manuscript-reference-check/scripts/sample_claims.py` | — | 2026-10-24 055ca32 |
| `skills/manuscript-reference-check/scripts/source_cache.py` | — | 2026-10-28 be4371c |
| `skills/manuscript-reference-check/scripts/support.py` | — | 2026-10-28 be4371c |
| `skills/manuscript-reporting-check/scripts/check_availability.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reporting-check/scripts/guidelines.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-reviewer-response/scripts/check_response.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-revision-marks/scripts/gdoc_shade.py` | — | 2026-11-01 d0e72fa |
| `skills/manuscript-revision-marks/scripts/rev_marks.py` | — | 2026-11-01 a234be4 |
| `skills/manuscript-revision-marks/scripts/typeset.py` | — | 2026-10-24 bc04fa9 |
| `skills/manuscript-story/scripts/comprehension.py` | — | 2026-11-20 92ec802 |
| `skills/manuscript-story/scripts/reader_metrics.py` | — | 2026-12-02 041aa1c |
| `skills/manuscript-write/scripts/draft.py` | — | 2026-12-02 ddbfcf1 |
| `skills/manuscript-write/scripts/inventory.py` | — | 2026-12-02 ae5a207 |
| `skills/manuscript-write/scripts/stories.py` | — | 2026-12-02 ae5a207 |
| `tests/conftest.py` | — | 2026-10-28 be4371c |
| `tests/test_ai_use.py` | — | 2026-10-25 7f13c86 |
| `tests/test_apply_edits_0_46.py` | — | 2026-10-28 46b0243 |
| `tests/test_checks_0_19.py` | — | 2026-10-24 bc04fa9 |
| `tests/test_citation.py` | — | 2026-10-28 ff977e4 |
| `tests/test_claim_sample.py` | — | 2026-11-19 142a8e0 |
| `tests/test_coauthors.py` | — | 2026-11-23 c9ba110 |
| `tests/test_code_claims.py` | — | 2026-10-25 8055b09 |
| `tests/test_comprehension.py` | — | 2026-11-20 92ec802 |
| `tests/test_contracts_0_19.py` | — | 2026-10-28 44e0e53 |
| `tests/test_dashboard.py` | — | 2026-11-01 8b63e51 |
| `tests/test_dashboard_ars_views.py` | — | 2026-11-14 08479aa |
| `tests/test_dashboard_todo.py` | — | 2026-11-15 07b60f6 |
| `tests/test_decision_options.py` | — | 2026-11-15 177c67d |
| `tests/test_editing_0_19.py` | — | 2026-10-25 64ab5ff |
| `tests/test_endofrun_0_19.py` | — | 2026-11-01 6de1a0a |
| `tests/test_evals.py` | — | 2026-10-24 c3c2dae |
| `tests/test_export_docx.py` | — | 2026-11-01 6497d1f |
| `tests/test_export_gdoc.py` | — | 2026-11-02 6b508c6 |
| `tests/test_figures.py` | — | 2026-11-15 4452f25 |
| `tests/test_gdoc_shade.py` | — | 2026-11-01 d0e72fa |
| `tests/test_guard_false_alarms.py` | — | 2026-10-25 f7aa380 |
| `tests/test_guard_only_summary.py` | — | 2026-10-24 6dd724f |
| `tests/test_improve_revise.py` | — | 2026-12-02 041aa1c |
| `tests/test_integrity_check.py` | — | 2026-11-01 9c6e7f2 |
| `tests/test_isolation_length_0_47.py` | — | 2026-10-28 019aed1 |
| `tests/test_journal_0_19.py` | — | 2026-10-28 07952a3 |
| `tests/test_journal_speed.py` | — | 2026-11-15 a8f24ad |
| `tests/test_letters.py` | — | 2026-11-20 8310b48 |
| `tests/test_mark_people.py` | — | 2026-11-01 57d6609 |
| `tests/test_marks_0_19.py` | — | 2026-10-24 bc04fa9 |
| `tests/test_moved_from_cache_0_49.py` | — | 2026-10-28 be4371c |
| `tests/test_other_models.py` | — | 2026-10-28 f4823bf |
| `tests/test_panels_0_19.py` | — | 2026-10-28 019aed1 |
| `tests/test_peer_review.py` | — | 2026-10-24 6dd724f |
| `tests/test_peer_review_workspaces.py` | — | 2026-11-15 4452f25 |
| `tests/test_plugin_eval.py` | — | 2026-10-24 c3c2dae |
| `tests/test_portability.py` | — | 2026-11-19 33c7933 |
| `tests/test_progress_records.py` | — | 2026-10-28 5eefa4f |
| `tests/test_progress_view.py` | — | 2026-10-27 c426b50 |
| `tests/test_project_runs.py` | — | 2026-10-27 33e5d22 |
| `tests/test_prose_edit.py` | — | 2026-10-24 bc04fa9 |
| `tests/test_recheck.py` | — | 2026-11-01 3615622 |
| `tests/test_reference_check.py` | — | 2026-11-19 142a8e0 |
| `tests/test_report_only_versions.py` | — | 2026-10-27 33e5d22 |
| `tests/test_reporting_check.py` | — | 2026-10-19 923cc27 |
| `tests/test_results_numbers_0_75.py` | — | 2026-12-02 041aa1c |
| `tests/test_reviewer_response.py` | — | 2026-10-24 c3c2dae |
| `tests/test_revision_changes.py` | — | 2026-10-28 67fa36b |
| `tests/test_revision_marks.py` | — | 2026-11-01 a234be4 |
| `tests/test_run_assembly_0_44.py` | — | 2026-11-01 250a022 |
| `tests/test_runs_0_19.py` | — | 2026-10-27 34750ec |
| `tests/test_scripts.py` | — | 2026-11-15 214cede |
| `tests/test_section_roles.py` | — | 2026-10-28 f213505 |
| `tests/test_settings.py` | — | 2026-10-27 33e5d22 |
| `tests/test_story.py` | — | 2026-10-19 4185d43 |
| `tests/test_supplement_path_0_65.py` | — | 2026-11-15 4452f25 |
| `tests/test_supplement_recheck_0_45.py` | — | 2026-10-28 94d8745 |
| `tests/test_typeset.py` | — | 2026-10-24 bc04fa9 |
| `tests/test_venue_dates.py` | — | 2026-10-28 07952a3 |
| `tests/test_venue_effort.py` | — | 2026-11-02 1c12171 |
| `tests/test_venue_rules.py` | — | 2026-11-15 214cede |
| `tests/test_venue_structure.py` | — | 2026-11-15 214cede |
| `tests/test_windows_run_0_70.py` | — | 2026-11-19 142a8e0 |
| `tests/test_write.py` | — | 2026-12-02 ddbfcf1 |
