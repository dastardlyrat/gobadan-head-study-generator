import base64, hashlib, json, sys, zlib
from pathlib import Path

doc = json.loads(Path(sys.argv[1]).read_text())
mode = sys.argv[2]
blob = {'jpeg': doc['original_jpeg'], 'rgb': doc['raster'], 'head': doc['head_study']['crop_png']}[mode]
data = base64.b64decode(blob['data'], validate=True)
if blob['encoding'] == 'zlib+base64':
    data = zlib.decompress(data)
if len(data) != blob['byte_length'] or hashlib.sha256(data).hexdigest() != blob['sha256']:
    raise ValueError('Payload integrity check failed')
Path(sys.argv[3]).write_bytes(data)
