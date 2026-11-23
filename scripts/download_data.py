"""Optional: restore the original public UCI CSV. Training does not need Internet."""
import sys,io,zipfile,urllib.request,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.settings import DATA
URL='https://archive.ics.uci.edu/static/public/529/early+stage+diabetes+risk+prediction+dataset.zip'
if __name__=='__main__':
    raw=urllib.request.urlopen(URL,timeout=60).read()
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        files=[n for n in z.namelist() if n.endswith('.csv')]
        if len(files)!=1:raise RuntimeError('Check dataset archive layout before overwriting data.')
        csv=z.read(files[0])
    expected='7889d9d0beb7dd1ccc58da99f72763f16afb259b5dbbaa086f8195366ff66137'
    if hashlib.sha256(csv).hexdigest()!=expected:raise RuntimeError('Dataset bytes changed; review the new source before using it.')
    (DATA/'early_stage.csv').write_bytes(csv);print('Verified original CSV saved.')
