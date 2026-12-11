# dbGIST

dbGIST is an online database and analysis platform for gastrointestinal stromal tumor (GIST) multi-omics data.

Website:

```text
https://www.dbgist.com/
```

The web interface is designed for interactive exploration. The same platform also provides a unified HTTP API for programmatic access, batch queries, result retrieval, and table export.

## Quick Summary

Use the website if you want to explore figures and run analyses interactively.

Use the API if you want to:

- query many genes or features in batches
- integrate dbGIST results into your own scripts or applications
- retrieve JSON analysis results
- download result tables as CSV or XLSX files

API base URL:

```text
https://www.dbgist.com/api/v1
```

## Supported Modules

| Module | API name | Input examples | Main analyses |
|---|---|---|---|
| Transcriptomics | `transcriptomics` | `KIT`, `MCM7` | feature check, summary, clinical association, survival, drug response |
| Noncoding RNA | `noncoding` | miRNA/circRNA/lncRNA ID | feature check, summary, clinical association, drug response |
| Proteomics | `proteomics` | gene/protein symbol | feature check, summary, clinical association, survival, drug response |
| Phosphoproteomics | `phosphoproteomics` | phosphosite or gene symbol | feature check, summary, clinical association, survival |
| Single cell | `singlecell` | gene symbol | feature check, summary, per-dataset analysis, async jobs |

## API Response Structure

All JSON API responses use the same top-level structure:

```json
{
  "ok": true,
  "module": "transcriptomics",
  "endpoint": "summary",
  "data": {},
  "error": null,
  "meta": {
    "request_id": "generated-per-request",
    "version": "v1",
    "generated_at": "2026-04-24T00:00:00.000Z"
  }
}
```

| Field | Meaning |
|---|---|
| `ok` | Whether the request succeeded |
| `module` | The dbGIST module that handled the request |
| `endpoint` | The API operation that was called |
| `data` | The actual result payload |
| `error` | Error code and message when `ok=false` |
| `meta` | Request ID, API version, and generated time |

Recommended client logic:

1. Check `ok`.
2. If `ok=true`, read `data`.
3. If `ok=false`, inspect `error`.

## Check API Status

Platform health:

```bash
curl -s 'https://www.dbgist.com/api/v1/health'
```

List all modules and capabilities:

```bash
curl -s 'https://www.dbgist.com/api/v1/modules'
```

Check whether a specific module is ready:

```bash
curl -s 'https://www.dbgist.com/api/v1/transcriptomics/ready'
```

## Endpoint Overview

Replace `{module}` with one of:

```text
transcriptomics
noncoding
proteomics
phosphoproteomics
singlecell
```

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/v1/{module}/health` | Simple module health check |
| `GET` | `/api/v1/{module}/ready` | Check whether data and analysis functions are loaded |
| `GET` | `/api/v1/{module}/capabilities` | Show supported analyses for the module |
| `POST` | `/api/v1/{module}/features/check` | Check whether one or more features exist in eligible datasets |
| `POST` | `/api/v1/{module}/summary` | Get a summary-first result for one feature |
| `POST` | `/api/v1/{module}/analysis/clinical` | Run clinical association analysis |
| `POST` | `/api/v1/{module}/analysis/survival` | Run survival analysis when supported |
| `POST` | `/api/v1/{module}/analysis/drug-response` | Run drug-response analysis when supported |

## Example 1: Check Whether Genes Are Available

This endpoint is useful before running downstream analyses.

```bash
curl -s \
  -H 'Content-Type: application/json' \
  -d '{"features":["MCM7","KIT","NO_SUCH_GENE"]}' \
  'https://www.dbgist.com/api/v1/transcriptomics/features/check'
```

Important result fields:

| Field | Meaning |
|---|---|
| `gene` | Queried gene or feature |
| `available` | Whether it is available for analysis |
| `datasets` | Dataset IDs where the feature is found |

Example response:

```json
{
  "ok": true,
  "data": {
    "results": [
      {
        "gene": "MCM7",
        "available": true,
        "datasets": ["GSE8167", "GSE14755", "GSE15966"]
      },
      {
        "gene": "NO_SUCH_GENE",
        "available": false,
        "datasets": []
      }
    ]
  }
}
```

In real responses, `datasets` may contain more dataset IDs.

## Example 2: Get a Feature Summary

```bash
curl -s \
  -H 'Content-Type: application/json' \
  -d '{"feature":"MCM7"}' \
  'https://www.dbgist.com/api/v1/transcriptomics/summary'
```

The `summary` endpoint is a good first step because it tells you whether the feature is available and which analysis blocks may be useful.

Common result blocks:

| Result block | Meaning |
|---|---|
| `available` | Whether the feature can be analyzed |
| `datasets` | Matched datasets |
| `clinical_associations` | Clinical variables that can be analyzed or plotted |
| `survival` | Survival statistics when available |
| `drug_resistance` | Drug-response summary when available |

## Example 3: Clinical Association Analysis

```bash
curl -s \
  -H 'Content-Type: application/json' \
  -d '{"feature":"MCM7"}' \
  'https://www.dbgist.com/api/v1/transcriptomics/analysis/clinical'
```

For transcriptomics, clinical association analysis may include variables such as:

| Variable | Meaning |
|---|---|
| `Risk` | Risk category |
| `Mutation_ID` | Mutation type |
| `Age` | Age |
| `Site` | Tumor site |
| `Gender` | Gender |
| `Stage` | Stage |
| `Tumor_size` | Tumor size |
| `Grade` | Grade |
| `Metastatic_Primary` | Primary/metastatic status |

The JSON result may include base64-encoded plot artifacts. If you only need a clean table, use the CSV/XLSX export options below.

## Example 4: Survival Analysis

```bash
curl -s \
  -H 'Content-Type: application/json' \
  -d '{"feature":"MCM7","type":"OS","cutoff":"Auto"}' \
  'https://www.dbgist.com/api/v1/transcriptomics/analysis/survival'
```

Request fields:

| Field | Example | Meaning |
|---|---|---|
| `feature` | `MCM7` | Gene, protein, phosphosite, or feature to analyze |
| `type` | `OS` or `PFS` | Survival endpoint |
| `cutoff` | `Auto`, `Median`, `Mean` | Method for splitting high/low groups |

Typical statistics:

| Field | Meaning |
|---|---|
| `dataset` | Dataset used for this result |
| `hazard_ratio` | Cox model hazard ratio |
| `p_value` | Survival association p value |
| `ci_lower`, `ci_upper` | 95% confidence interval |
| `n_high`, `n_low` | Number of samples in high/low groups |

## Example 5: Drug-Response Analysis

```bash
curl -s \
  -H 'Content-Type: application/json' \
  -d '{"feature":"MCM7"}' \
  'https://www.dbgist.com/api/v1/transcriptomics/analysis/drug-response'
```

For the transcriptomics module, the drug-response analysis currently focuses on imatinib response when the underlying cohort contains both expression data and response labels.

Typical statistics:

| Field | Meaning |
|---|---|
| `dataset` | Dataset used for the result |
| `matched_samples` | Number of matched expression/clinical response samples |
| `auc` | ROC AUC |
| `groups.Sensitive` | Number of sensitive samples in exported tables |
| `groups.Resistant` | Number of resistant samples in exported tables |

## Download Result Tables

By default, result endpoints return JSON. To download a table, append one of these query parameters to the same endpoint:

```text
?format=csv
```

or:

```text
?format=xlsx
```

Supported export formats:

| Endpoint | CSV | XLSX |
|---|---:|---:|
| `/summary` | yes | yes |
| `/features/check` | yes | yes |
| `/analysis/clinical` | yes | yes |
| `/analysis/survival` | yes | yes |
| `/analysis/drug-response` | yes | yes |

The exported tables remove large plot/base64 fields and keep table-friendly fields, such as:

```text
dataset
status
hazard_ratio
p_value
auc
matched_samples
groups.Sensitive
groups.Resistant
error
```

### Download Drug-Response Results as XLSX

```bash
curl -L -o MCM7_drug_response.xlsx \
  -H 'Content-Type: application/json' \
  -d '{"feature":"MCM7"}' \
  'https://www.dbgist.com/api/v1/transcriptomics/analysis/drug-response?format=xlsx'
```

### Download Survival Results as CSV

```bash
curl -L -o MCM7_survival.csv \
  -H 'Content-Type: application/json' \
  -d '{"feature":"MCM7","type":"OS","cutoff":"Auto"}' \
  'https://www.dbgist.com/api/v1/transcriptomics/analysis/survival?format=csv'
```

### Download Batch Feature Availability as CSV

```bash
curl -L -o transcriptomics_feature_check.csv \
  -H 'Content-Type: application/json' \
  -d '{"features":["MCM7","KIT","NO_SUCH_GENE"]}' \
  'https://www.dbgist.com/api/v1/transcriptomics/features/check?format=csv'
```

## Python Examples

### Retrieve JSON

```python
import requests

base = "https://www.dbgist.com/api/v1"

payload = {
    "feature": "MCM7",
    "type": "OS",
    "cutoff": "Auto",
}

response = requests.post(
    f"{base}/transcriptomics/analysis/survival",
    json=payload,
    timeout=120,
)

result = response.json()

if result["ok"]:
    print(result["data"]["statistics"])
else:
    print(result["error"])
```

### Download XLSX

```python
import requests

url = "https://www.dbgist.com/api/v1/transcriptomics/analysis/drug-response?format=xlsx"

response = requests.post(url, json={"feature": "MCM7"}, timeout=120)
response.raise_for_status()

with open("MCM7_drug_response.xlsx", "wb") as f:
    f.write(response.content)
```

## R Examples

### Retrieve JSON

```r
library(httr)
library(jsonlite)

base <- "https://www.dbgist.com/api/v1"

res <- POST(
  paste0(base, "/transcriptomics/analysis/survival"),
  body = list(feature = "MCM7", type = "OS", cutoff = "Auto"),
  encode = "json",
  timeout(120)
)

obj <- content(res, as = "parsed", type = "application/json")

if (isTRUE(obj$ok)) {
  print(obj$data$statistics)
} else {
  print(obj$error)
}
```

### Download CSV

```r
library(httr)

url <- "https://www.dbgist.com/api/v1/transcriptomics/features/check?format=csv"

res <- POST(
  url,
  body = list(features = c("MCM7", "KIT", "NO_SUCH_GENE")),
  encode = "json",
  write_disk("transcriptomics_feature_check.csv", overwrite = TRUE),
  timeout(120)
)

stop_for_status(res)
```

## Recommended Workflow

For most programmatic use cases:

1. Call `features/check` to confirm that the feature exists.
2. Call `summary` to see what result blocks are available.
3. Run `clinical`, `survival`, or `drug-response` depending on the scientific question.
4. Add `?format=csv` or `?format=xlsx` when a downloadable table is needed.

## Interpretation Notes

- `data.datasets` means the queried feature exists in those datasets. It does not always mean every downstream analysis used every listed dataset.
- Some legacy clinical analyses use predefined dataset bundles for specific clinical variables.
- Survival and drug-response endpoints return dataset/provenance fields when the upstream analysis can identify the selected cohort.
- Clinical JSON responses may include plot artifacts; table exports remove large plot/base64 fields.
- Unsupported analyses return a structured JSON error with `ok=false`.

## Local Development

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Build for production:

```bash
npm run build
```

## Citation and Contact

Please cite dbGIST or the associated publication when using this resource in research.

For questions, bug reports, or feature requests, please use GitHub Issues.
