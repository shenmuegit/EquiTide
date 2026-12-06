"""Run the paper executor with its GET-only curl transport."""
import runpy,sys
from pathlib import Path
T=Path(__file__).resolve().parents[1]
import curl_public_get
if __name__=='__main__':
    if '--hold-lock' not in sys.argv:
        sys.argv.append('--hold-lock')
    runpy.run_path(str(T/'run.py'))['main'](opener=curl_public_get.urlopen)
