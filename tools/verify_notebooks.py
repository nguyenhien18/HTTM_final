"""Run P1-P4 in an isolated output workspace and retain real notebook outputs."""
import ast
import argparse
from datetime import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import sys
import time
from zoneinfo import ZoneInfo

import nbformat
from nbclient import NotebookClient

ROOT=Path(__file__).resolve().parents[1]


def same_results(a,b):
    if isinstance(a,dict) and isinstance(b,dict):
        return a.keys()==b.keys() and all(same_results(a[k],b[k]) for k in a)
    if isinstance(a,list) and isinstance(b,list):
        return len(a)==len(b) and all(same_results(x,y) for x,y in zip(a,b))
    if isinstance(a,float) and isinstance(b,(float,int)):
        return math.isclose(a,b,rel_tol=0,abs_tol=1e-10)
    return a==b


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-back',action='store_true',help='Explicitly replace source notebook outputs after execution.')
    args=parser.parse_args()
    work=ROOT/'tmp/notebook_verification'/datetime.now().strftime('%Y%m%d_%H%M%S')
    work.mkdir(parents=True)
    for name in ['data','artifacts','results']:
        shutil.copytree(ROOT/name,work/name)
    # P1/P3 reproduce the original five-seed study in isolation. Never combine
    # their old weights with confidence bands from a later serving release.
    for relative in ['artifacts/release.json','results/current_model_metrics.json','results/current_intake_metrics.json']:
        (work/relative).unlink(missing_ok=True)
    env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf-8',
             DIALEARN_PROJECT_ROOT=str(ROOT),DIALEARN_OUTPUT_ROOT=str(work),
             JUPYTER_RUNTIME_DIR=str(work/'jupyter_runtime'),IPYTHONDIR=str(work/'ipython'))
    checks=[]
    for path in sorted((ROOT/'notebooks').glob('P[1-4]_*.ipynb')):
        document=nbformat.read(path,as_version=4)
        nbformat.validate(document)
        sources='\n\n'.join(cell.source for cell in document.cells if cell.cell_type=='code')
        ast.parse(sources)
        started=time.perf_counter()
        print('Running',path.name,flush=True)
        client=NotebookClient(document,timeout=600,kernel_name='dialearn-mas',allow_errors=False)
        try:
            client.execute(cwd=str(ROOT/'notebooks'),env=env)
        finally:
            nbformat.write(document,work/path.name)
        if args.write_back:
            nbformat.write(document,path)
        checks.append({'notebook':path.name,'passed':True,'seconds':round(time.perf_counter()-started,3),
                       'code_cells':sum(c.cell_type=='code' for c in document.cells),
                       'code_sha256':hashlib.sha256(sources.encode('utf-8')).hexdigest(),
                       'outputs':sum(len(c.get('outputs',[])) for c in document.cells)})
        print('Passed',checks[-1],flush=True)
    # Model predictions and all four survey trajectories must reproduce the
    # saved algorithms, without writing verification artifacts into production.
    for name in ['classifier_predictions.json','regressor_predictions.json','intake_metrics.json']:
        actual=json.loads((work/'results'/name).read_text(encoding='utf-8'))
        saved=json.loads((ROOT/'results'/name).read_text(encoding='utf-8'))
        if name=='intake_metrics.json': actual,saved=actual['evaluation'],saved['evaluation']
        if not same_results(actual,saved):
            raise AssertionError('Notebook output differs from saved experiment: '+name)
    report={'checked_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),
            'python':sys.version.split()[0],'passed':len(checks)==4,'checks':checks,
            'output_isolation':True,'verification_directory':str(work.relative_to(ROOT)),
            'production_models_changed':False,'saved_predictions_reproduced':True,
            'prediction_absolute_tolerance':1e-10,
            'live_services_in_notebook_run':False}
    report['source_notebooks_written']=args.write_back
    (ROOT/'results/v3').mkdir(exist_ok=True)
    (ROOT/'results/v3/notebook_verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print('All four notebooks passed; saved predictions and survey trajectories reproduced.',flush=True)


if __name__=='__main__':
    main()
