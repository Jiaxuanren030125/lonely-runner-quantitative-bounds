"""Replay the finite parts of the 2.00005 N theorem. See the article on the height bound.
Run: python -B -X utf8 rounds/R008/P/window_replay.py --jobs 4
Solvers supply candidate LRAT derivations. No SAT exit code alone is accepted.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("assertions required")
R = Path(__file__).resolve().parents[1]
W = R.parent/"R004"/"WindowReview"
LEAN = Path.home()/".elan"/"toolchains"/"leanprover--lean4---v4.32.0"

def invoke(args):
    proc = subprocess.run(list(map(str, args)), stdout=subprocess.PIPE,
                          cwd=R.parents[1], check=True)
    return proc.stdout.decode("utf-8").replace("\r\n","\n").strip()

def script(job):
    name,*args=job.split()
    path=R/(name+".py")
    if name.startswith("old/"):
        path=W/(name[4:]+".py")
    result=invoke([sys.executable,"-B","-X","utf8",path,*args])
    if name.startswith("old/"):
        reference=path.with_suffix(".log").read_text(encoding="utf-8")
        if result.split()!=reference.split():
            # SAT hint lengths may vary across versions. The arithmetic
            # coverage script reads the archived table, so require agreement
            # of all non-statistical fields for the two parameter tables.
            key=name[4:]
            if key not in ("extra","mix","through7841"):
                raise RuntimeError("archived output mismatch: "+name)
            def jobs(s):
                return [row[:-2] for line in s.splitlines() if (row:=line.split())
                        and row[0] in ("fixed","affine")]
            if jobs(result)!=jobs(reference):
                raise RuntimeError("coverage mismatch: "+name)
            print(job, "recomputed proof statistics differ",flush=True)
    if not result:
        raise RuntimeError("missing output for "+job)
    print(job,"|",result.splitlines()[-1],flush=True)
    if name=="P/extend":
        print(job,"|",result.splitlines()[-2],flush=True)

def trial():
    prefix=[]
    if os.environ.get("CC"):
        prefix=[os.environ["CC"]]
    elif os.name=="nt" and (LEAN/"bin"/"clang.exe").is_file():
        prefix=[LEAN/"bin"/"clang.exe","-L"+str(LEAN/"lib"),
                "--sysroot="+str(LEAN),"-fuse-ld=lld"]
    else:
        prefix=[shutil.which("cc") or "clang"]
    with TemporaryDirectory() as work:
        outputs=[]
        for mode in ([],["-DPLAIN"]):
            binfile=Path(work)/("primes"+str(len(mode))+(".exe" if os.name=="nt" else ""))
            invoke([*prefix,"-std=c11","-O3",*mode,R/"P"/"ray_primes.c","-o",binfile])
            outputs.append(invoke([binfile]))
        if outputs[0]!=outputs[1] or not outputs[0].endswith("PASS"):
            raise RuntimeError("trial division verification failed")
        print("C11 accelerated and plain trial division agree\n"+outputs[0],flush=True)

def group(label):
    if label=="trial":
        return trial()
    for job in TASKS[label]:
        script(job)

TASKS={
    "offsets":["old/extra","old/coverage"],
    "old":["old/clauses","old/checks","old/through7841"],
    "mixed":["old/mix"],
    "extend":["P/extend 20000 44999"],
    "budget":["A/budget","A/budget4","A/rays","D/roots","D/feeproof"],
    "ranges":["D/decrease","D/decrease2","A/certificate","A/after","Q/pack-replay"],
    "large":["P/ray_finite"],
    "rest":["P/extend 45000 99999","P/extend 100000 159999",
            "P/extend 160000 214999","P/extend 215000 259999","P/extend 260000 299999"],
    "trial":[],
    "core":["P/ray","A/ray-check","P/ray_plus","A/weighted-check"],
}

if __name__=="__main__":
    opt=argparse.ArgumentParser(description=__doc__)
    opt.add_argument("--jobs",type=int,default=1)
    opt.add_argument("--only",nargs="+",choices=list(TASKS))
    args=opt.parse_args()
    groups=args.only or list(TASKS)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(group,groups))
    print("PARTIAL" if args.only else "FULL FINITE REPLAY PASSED",*groups)
