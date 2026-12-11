# /// script
# requires-python = ">=3.11"
# dependencies = ["typer>=0.12", "httpx>=0.27", "pydantic>=2.6", "pyyaml>=6"]
# ///
"""Run an installed reference checker under a metadata and cited-source host allowlist."""
import os
import runpy
import sys
from pathlib import Path

import httpx

allowed_hosts = {
    "api.crossref.org", "api.datacite.org", "doi.org", "api.biorxiv.org",
    "eutils.ncbi.nlm.nih.gov", "www.ebi.ac.uk", "europepmc.org",
    "export.arxiv.org", "arxiv.org", "pmc.ncbi.nlm.nih.gov",
    "api.unpaywall.org", "data.crossref.org",
}
original = httpx.Client._send_single_request

def request(client, req):
    if req.url.host not in allowed_hosts:
        print(f"Blind scope omitted request to {req.url.host}", file=sys.stderr)
        raise httpx.ConnectError("outside blind reference scope", request=req)
    return original(client, req)

httpx.Client._send_single_request = request
target = Path(sys.argv.pop(1)).resolve()
sys.argv[0] = os.fspath(target)
sys.path.insert(0, os.fspath(target.parent))
runpy.run_path(os.fspath(target), run_name="__main__")
