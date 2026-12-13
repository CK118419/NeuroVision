"""Download pinned ONNX Runtime Web dependencies once on an internet-connected PC."""
from pathlib import Path
import json, urllib.request
root=Path(__file__).resolve().parents[1]; dest=root/'vendor'; dest.mkdir(exist_ok=True)
base='https://cdn.jsdelivr.net/npm/onnxruntime-web@1.22.0/'
with urllib.request.urlopen('https://data.jsdelivr.com/v1/package/npm/onnxruntime-web@1.22.0/flat') as r: files=json.load(r)['files']
paths=[x['name'] for x in files if x['name']=='/dist/ort.min.js' or (x['name'].startswith('/dist/ort-wasm') and x['name'].endswith(('.wasm','.mjs','.js')))]
if not paths or '/dist/ort.min.js' not in paths: raise RuntimeError('Runtime file listing unavailable')
for p in paths:
    out=dest/Path(p).name
    print('Downloading',out.name,flush=True)
    urllib.request.urlretrieve(base+p.lstrip('/'),out)
print('Runtime files saved. Test all selected models with the network disconnected before the exhibition.')
