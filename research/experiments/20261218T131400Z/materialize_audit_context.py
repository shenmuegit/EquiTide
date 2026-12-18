"""Temporary materialization of immutable audit context for exact local reproduction."""
import gzip,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parent;ctx=R/"context.json";assert not ctx.exists();ctx.write_bytes(gzip.decompress((R/"context.json.gz").read_bytes()))
try:
 for script in ["audit.py","forward.py"]:
  args=[sys.executable,"-B",str(R/script)]+(["verify"] if script=="forward.py" else [])
  z=subprocess.run(args,cwd=R.parents[2]);assert z.returncode==0,(script,z.returncode)
finally:
 ctx.unlink(missing_ok=True)
