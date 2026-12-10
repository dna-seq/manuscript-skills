# Criteria (software-methods + reproducibility), written before reading the manuscript

C1. The resource's contents cannot be traced to their sources: source datasets lack accessions, versions or release dates, or the inclusion, exclusion and harmonisation steps (normalisation, identifier mapping, batch handling) are not stated as rules, so a user cannot tell what the database holds or rebuild it.
C2. Access and longevity are inadequate for a Tools and Resources paper: no bulk download or API, no versioned release of the database, no licence for data and code, or code not deposited in a public archive at the version described.
C3. The LLM/AI layer is not specified or evaluated well enough to trust: model, version, prompts, decoding settings not given; no error/hallucination rate with denominators against an independent reference; no baseline without the LLM; no statement of what the user sees as sourced versus inferred.
C4. A headline figure or table cannot be regenerated from the stated inputs and released code (missing parameters, thresholds, seeds, software versions, or supplementary files referred to but absent).
C5. The in-vitro experiments that validate a claim from the resource are under-replicated or under-described (replicate numbers and type, cell line source/authentication/mycoplasma, reagents, statistics), or have less replication than the main result while carrying a claim.
C6. Constants, thresholds and curated subsets (gene lists, cutoffs, selection of datasets) are set without a stated reason or sensitivity check, and their completeness against the source is not stated, so a reader may take a subset for the whole.
C7. Terms, scores or methods are used inconsistently (one name for two things, or two names for one), preventing exact repetition.
