"""Replay the numerical parts of the accompanying research articles.
Use Python 3.10 or later, with assertions enabled. See ../README.md for dependencies.
"""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
LEAN = Path.home()/".elan/toolchains/leanprover--lean4---v4.32.0"
PY = [sys.executable,"-B","-X","utf8","-u"]

def digest(data):
    return hashlib.sha256(data).hexdigest()

def cbuild(source, work, name, trap=False):
    if os.name=="nt" and not os.environ.get("CC") and (LEAN/"bin/clang.exe").exists():
        cmd=[LEAN/"bin/clang.exe","-L"+str(LEAN/"lib"),"--sysroot="+str(LEAN),"-fuse-ld=lld"]
    else:
        cmd=[os.environ.get("CC") or shutil.which("clang") or "cc"]
    exe=work/(name+(".exe" if os.name=="nt" else ""))
    print("Compile",source.name,digest(source.read_bytes()),"compiler",Path(cmd[0]).name,"trap",trap)
    subprocess.run([*cmd,"-std=c11","-O3",*(["-ftrapv"] if trap else []),source,"-o",exe],check=True)
    return exe

def launch(cwd, script, *args, required=None, show=True):
    src=cwd/script
    print("RUN",script, *(Path(a).name if isinstance(a,Path) else a for a in args),
          "LF sha256",digest(src.read_bytes().replace(b"\r\n",b"\n")),flush=True)
    proc=subprocess.run([*PY,script,*map(str,args)],cwd=cwd,stdout=subprocess.PIPE)
    out=proc.stdout.decode("utf-8").replace("\r\n","\n")
    if show or proc.returncode:
        print(out.rstrip(),flush=True)
    proc.check_returncode()
    if required:
        assert required in out,(script,required)
    return out

def check(which, workers):
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise RuntimeError("Python assertions must be enabled.")
    print("Python",sys.version.split()[0],"suite",which)
    with TemporaryDirectory(prefix="lrc-verify-") as temp:
        work=Path(temp)
        wd = HERE/("paired-gap" if which=="gap" else which)
        if which=="height":
            sat=os.environ.get("CADICAL") or LEAN/"bin/cadical.exe"
            if Path(sat).is_file():
                print("CaDiCaL",digest(Path(sat).read_bytes()))
            launch(wd,"rounds/R008/P/window_replay.py","--jobs",workers,required="FULL FINITE REPLAY PASSED")
        if which=="gap":
            launch(wd,"P/sharp_kernel.py")
            launch(wd,"P/fast_mark.py")
            exe=cbuild(wd/"Verify/bound.c",work,"bound",trap=True)
            launch(wd,"Verify/verify.py","--program",exe,required="PASS 19 ranges, 62410 bands, minimum 10269 units")
        if which=="large":
            exe=cbuild(wd/"rounds/R004/RowCharge/charge.c",work,"charge",trap=True)
            launch(wd,"rounds/R008/P/pair_kernel.py")
            launch(wd,"rounds/R008/P/sharp_kernel.py")
            output=launch(wd,"rounds/R008/P/b508.py",exe,workers,show=False,required="PASS")
            p=work/"regenerated.txt"
            p.write_bytes(output.encode("utf-8"))
            base=(wd/"rounds/R008/P/b508-result.txt").read_text(encoding="utf-8-sig")
            print("Price transcript LF SHA256", digest(p.read_bytes()),"original SHA256",digest(base.encode("utf8")))
            print("Same tokens as archived transcript:",output.split()==base.split())
            assert output.split()==base.split()
            launch(wd,"rounds/R008/P/b508_check.py",p,required="PASS")
        if which=="dispersed":
            launch(wd,"verify_dispersed.py",required="All exact checks passed.")
            launch(wd,"independent.py",required="PASS")
        if which=="spectrum":
            launch(wd,"verify_spectrum.py",required="Exact threshold comparisons: 37714")
        if which=="rank":
            launch(wd,"rank_three.py")
            exe=cbuild(wd/"rank_five.c",work,"rank_five")
            out=launch(wd,"rank_five.py",exe,show=False)
            p=work/"rank-five-replay.txt"
            p.write_bytes(out.encode("utf8"))
            assert out.split()==(wd/"rank_five.txt").read_text(encoding="utf-8-sig").split()
            print("Complete rank-five replay, LF SHA256",digest(p.read_bytes()))
            launch(wd,"check_tables.py",p,required="Rank-five stdout summary matches")
        if which=="supplement":
            supp=work/"supplement"
            shutil.copytree(wd,supp)
            def with_log(path, marker):
                output=launch(supp,path,required=marker)
                reference=(supp/path).with_suffix('.log').read_text(encoding='utf-8-sig')
                assert output.split()==reference.split(),path
            with_log("rounds/R004/Six/short.py","uniform measure at least 1841/1540960200")
            apath="rounds/R008/D/all-m-paper/"
            with_log(apath+"predecessor.py","PASS: 6485 triples")
            with_log(apath+"nonpredecessor.py","Near case OK, configurations 251740")
            launch(supp,"rounds/R005/P/quartic.py",required="65536")
            launch(supp,"rounds/R005/P/even_test.py","100000000",required="survivors 0 []")
            launch(supp,"rounds/R005/P/triadic.py","100000000",required="exception resolved 53 27 10 26 52 2")
            tilt=supp/"rounds/R004/TiltCheck"
            cbuild(tilt/"bound.c",tilt,"bound",trap=True)
            launch(tilt,"check.py",required="PASS 18 ranges, 45611 bands, minimum 22696 units")
        print("PASS",which,"(finite checks only)",flush=True)

SUITES=("dispersed","spectrum","gap","large","rank","supplement","height")
if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("suite",choices=(*SUITES,"all"))
    ap.add_argument("--jobs",type=int,choices=range(1,9),default=4)
    args=ap.parse_args()
    for key in (SUITES if args.suite=="all" else (args.suite,)):
        check(key,args.jobs)
