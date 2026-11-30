"""Versioned local verification, preserving historical results and model artifacts."""
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT/'results/v3'


def main():
    OUTPUT.mkdir(exist_ok=True)
    env=dict(os.environ,GRAPH_BACKEND='sqlite',LLM_PROVIDER='off',PYTHONIOENCODING='utf-8')
    checks=[]
    def run(name,command,timeout=180):
        started=datetime.now(ZoneInfo('Asia/Bangkok')).isoformat()
        result=subprocess.run(command,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace',timeout=timeout)
        (OUTPUT/f'{name}.log').write_text(result.stdout,encoding='utf-8')
        checks.append({'name':name,'status':'PASS' if result.returncode==0 else 'FAIL','started_at':started,'exit_code':result.returncode,'log':f'results/v3/{name}.log'})
        print(name,checks[-1]['status'],flush=True)
    py=sys.executable
    npm=shutil.which('npm.cmd') or shutil.which('npm')
    if npm:
        run('frontend_build',[npm,'run','build'])
    else:
        checks.append({'name':'frontend_build','status':'FAIL','reason':'Node.js/npm is required to rebuild the React source.'})
    run('compile',[py,'-m','compileall','-q','app','scripts','tests'])
    run('pytest',[py,'-m','pytest','tests','-q','--tb=short','-p','no:cacheprovider','--basetemp=tmp/pytest_v3_release_'+datetime.now().strftime('%Y%m%d_%H%M%S'),'--junitxml=results/v3/tests.xml'])
    run('dom',['node','--test','tests/interface.test.cjs'])
    run('syntax_bundle',['node','--check','app/static/assets/app.js'])
    run('chat_metrics',[py,'scripts/evaluate_chat_v3.py'])
    run('development_eval',[py,'scripts/evaluate_development_v3.py'])
    run('retrieval',[py,'scripts/evaluate.py'])
    run('system_audit',[py,'scripts/evaluate_system.py'])
    release_path=ROOT/'artifacts/release.json'
    release=json.loads(release_path.read_text(encoding='utf-8')) if release_path.exists() else None
    protected=[p for folder in (['data/kb'] if release else ['artifacts','data/kb']) for p in (ROOT/folder).glob('*') if p.is_file()]
    protected += [ROOT/'data/early_stage.csv',ROOT/'data/progression.csv',ROOT/'results/model_metrics.json',ROOT/'results/intake_metrics.json']
    invariants=[]
    for path in protected:
        relative=path.relative_to(ROOT).as_posix()
        historical=subprocess.check_output(['git','rev-parse','HEAD:'+relative],cwd=ROOT,text=True).strip()
        current=subprocess.check_output(['git','hash-object','--path='+relative,relative],cwd=ROOT,text=True).strip()
        invariants.append({'path':relative,'unchanged':current==historical,'git_blob':current,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    checks.append({'name':'protected_data_models_kb','status':'PASS' if all(x['unchanged'] for x in invariants) else 'FAIL','files':invariants})
    if release:
        integrity=[{'path':name,'matches_release':(ROOT/name).is_file() and hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest} for name,digest in release['files'].items()]
        checks.append({'name':'trained_release_integrity','status':'PASS' if all(row['matches_release'] for row in integrity) else 'FAIL','files':integrity})
    git_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    diff=subprocess.check_output(['git','-c','core.safecrlf=false','diff','--binary'],cwd=ROOT,stderr=subprocess.DEVNULL)
    report={'version':'3.1.0','frontend':'React 19.3.1, esbuild','checked_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),
            'base_commit':git_head,'working_tree':'uncommitted local implementation; user changes preserved',
            'tracked_diff_sha256':hashlib.sha256(diff).hexdigest(),
            'python':platform.python_version(),'platform':platform.platform(),'backend':'sqlite','llm':'off',
            'status':'PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL','checks':checks,
            'not_covered':['Real browser at 390px and 1440px: CUA browser access host unavailable.',
                           'For actual full services see results/v3/full_verification.json.',
                           'No independent clinical or medical factuality evaluation.']}
    (OUTPUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    return 0 if report['status']=='PASS' else 1


if __name__=='__main__':
    raise SystemExit(main())
