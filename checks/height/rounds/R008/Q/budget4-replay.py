"""Reuse Q's independent RUP checker with A/budget4.py."""
from pathlib import Path
import runpy

if __name__=="__main__":
    if not __debug__:raise RuntimeError("assertions required")
    old=runpy.run_path(str(Path(__file__).with_name("budget-replay.py")))
    import budget4
    test=old["one"]
    test.__globals__["A"]=budget4
    results=[]
    for c in range(31,170,2):
        results.append(test(c))
        if c%10==9: print(c,*map(sum,zip(*results)),flush=True)
    print("PASS",len(results),*map(sum,zip(*results)))
