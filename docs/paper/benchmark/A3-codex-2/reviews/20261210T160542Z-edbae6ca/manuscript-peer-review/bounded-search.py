# /// script
# requires-python = ">=3.11"
# dependencies = ["typer>=0.12", "pyyaml>=6", "pydantic>=2.6"]
# ///
"""Cap the plugin's Europe PMC search request waits."""
from pathlib import Path
import runpy
import sys
import urllib.request

original = urllib.request.urlopen

def bounded(request, *args, timeout=90, **kwargs):
    return original(request, *args, timeout=min(timeout, 4), **kwargs)

urllib.request.urlopen = bounded
script = Path(sys.argv.pop(1)).resolve()
sys.path.insert(0, str(script.parent))
runpy.run_path(str(script), run_name="__main__")
