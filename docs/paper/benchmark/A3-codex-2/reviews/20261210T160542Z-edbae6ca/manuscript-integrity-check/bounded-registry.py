# /// script
# requires-python = ">=3.11"
# dependencies = ["typer>=0.12", "httpx>=0.27", "pydantic>=2.6", "pyyaml>=6"]
# ///
"""Run the unchanged plugin scanner with requests restricted to bibliographic services."""
from pathlib import Path
import runpy
import sys
import httpx

hosts = {
    "api.crossref.org", "api.datacite.org", "www.ebi.ac.uk", "doi.org",
    "data.crosscite.org", "export.arxiv.org", "eutils.ncbi.nlm.nih.gov",
    "api.biorxiv.org",
}
original = httpx.Client._send_single_request

def request(client, req):
    if req.url.host not in hosts:
        print(f"Blind scan skipped non-registry host {req.url.host}", file=sys.stderr)
        raise httpx.RequestError("Non-registry host excluded by blind protocol", request=req)
    req.extensions["timeout"] = {key: 4.0 for key in ("connect", "read", "write", "pool")}
    response = original(client, req)
    if response.status_code == 429 or response.status_code >= 500:
        raise httpx.RequestError(f"Registry returned {response.status_code}", request=req)
    return response

httpx.Client._send_single_request = request
script = Path(sys.argv.pop(1)).resolve()
sys.path.insert(0, str(script.parent))
runpy.run_path(str(script), run_name="__main__")
