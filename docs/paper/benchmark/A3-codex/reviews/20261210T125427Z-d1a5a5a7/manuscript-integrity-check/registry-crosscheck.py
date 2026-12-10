# /// script
# requires-python = ">=3.11"
# ///
"""Retrieve citation metadata from registries, without following publisher URLs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import re
import sys
import urllib.parse
import urllib.request

paper=Path(sys.argv[1]).read_text()
entries=[]
for line in paper.split("## References\n",1)[1].splitlines():
    m=re.match(r"^(\d+)\. (.+?)(?: https://doi.org/(\S+))?$",line)
    if m:
        entries.append((int(m[1]),m[2],m[3]))

def resolve(entry):
    number, citation, doi=entry
    record={"reference":number,"citation":citation,"doi":doi,"registry":[]}
    endpoints=[]
    if doi:
        q=urllib.parse.quote(doi,safe="/")
        endpoints=(f"https://api.crossref.org/works/{q}", f"https://api.datacite.org/dois/{q}")
    else:
        query=urllib.parse.urlencode({"query.bibliographic":citation,"rows":2})
        endpoints=(f"https://api.crossref.org/works?{query}",)
    for endpoint in endpoints:
        try:
            with urllib.request.urlopen(endpoint,timeout=10) as response:
                raw=json.load(response)
            if "message" in raw:
                message=raw["message"]
                rows=message.get("items",[message])
                record["metadata"]=[{k: row[k] for k in ("title","DOI","issued","published","author","type","score","update-to") if k in row}
                                    for row in rows]
            else:
                meta=raw["data"]["attributes"]
                record["metadata"]={k:meta[k] for k in ("titles","doi","publicationYear","creators","types") if k in meta}
        except (OSError,ValueError,KeyError) as err:
            record["registry"].append({"host":urllib.parse.urlparse(endpoint).hostname,"result":str(err)})
        else:
            record["registry"].append({"host":urllib.parse.urlparse(endpoint).hostname,"result":"answered"})
            break
    return record

with ThreadPoolExecutor(max_workers=8) as pool:
    print(json.dumps(list(pool.map(resolve,entries)),indent=2,ensure_ascii=False))
