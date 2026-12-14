"""Build independent LaTeX articles and the two indexed PDF volumes.

Python >= 3.10, Tectonic and pypdf 6.21.4. Building does not run the numerical checks.
Use --offline for Tectonic cached files or --merge-only for existing individual PDFs.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from collections import Counter
import json
import re
import subprocess

from pypdf import PdfReader, PdfWriter
from pypdf.constants import PageLabelStyle
from pypdf.generic import NameObject, TextStringObject, ArrayObject

BASE = Path(__file__).resolve().parent
CONTENTS = json.loads((BASE / 'contents.json').read_text(encoding='utf-8'))
TITLE = 'Quantitative Bounds and Local Spectra for the Lonely Runner Problem'
AUTHOR = 'Jiaxuan Ren'

def latex(source, folder, offline):
    cmd = ['tectonic'] + (['-C'] if offline else [])
    proc = subprocess.run(cmd+['--untrusted','--keep-logs','--outdir',str(folder),str(source)],
                          cwd=source.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if proc.returncode:
        print(proc.stdout.decode('utf8','replace')[-1800:])
        proc.check_returncode()
    log=(folder/(source.stem+'.log')).read_text(encoding='utf8',errors='replace')
    for key in ('undefined references','undefined citations','multiply defined','missing character',
                'duplicate destination','overfull \\hbox','overfull \\vbox'):
        if key in log.lower():
            raise RuntimeError(f'{source.name}: {key} in the typesetting log.')
    print('Typeset',source.name,flush=True)

def name_targets(reader,prefix):
    """Every article has local section and page names. Isolate their destinations."""
    def new(key):
        return TextStringObject(prefix+'.'+str(key))
    def tree(t):
        if '/Names' in t:
            seq=t['/Names']
            for j in range(0,len(seq),2):
                seq[j]=new(seq[j])
        for kid in t.get('/Kids',[]):
            tree(kid.get_object())
        if '/Limits' in t:
            lim=t['/Limits']
            for j in range(len(lim)):
                lim[j]=new(lim[j])
    def link(obj):
        if obj.get('/A') is not None:
            act=obj['/A']
            if act.get('/S')=='/GoTo' and isinstance(act.get('/D'),str):
                act[NameObject('/D')]=new(act['/D'])
        if isinstance(obj.get('/Dest'),str):
            obj[NameObject('/Dest')]=new(obj['/Dest'])
    def outline(obj):
        while obj:
            node=obj.get_object()
            link(node)
            outline(node.get('/First'))
            obj=node.get('/Next')
    root=reader.root_object
    if '/Names' in root and '/Dests' in root['/Names']:
        tree(root['/Names']['/Dests'])
    if '/Outlines' in root:
        outline(root['/Outlines'].get('/First'))
    for page in reader.pages:
        for ref in page.get('/Annots',[]):
            link(ref.get_object())

def pages_for(reader):
    return {p.indirect_reference.idnum:i for i,p in enumerate(reader.pages)}

def links(reader,start=0):
    """Return (source page, type, target) for every navigation link."""
    pages=pages_for(reader)
    dests=reader.named_destinations
    out=[]
    for i,page in enumerate(reader.pages):
        for ref in page.get('/Annots',[]):
            a=ref.get_object()
            if a.get('/Subtype')!='/Link':
                continue
            action=a['/A'] if '/A' in a else {}
            if action.get('/S')=='/URI':
                url=str(action['/URI'])
                if not url.startswith(('https://','http://')):
                    raise ValueError(url)
                out.append((i+start,'url',url))
                continue
            target=action.get('/D',a.get('/Dest'))
            if isinstance(target,str):
                index=reader.get_destination_page_number(dests[target])
            else:
                index=pages[target[0].idnum]
            if index is None or index < 0:
                raise ValueError((i,target))
            out.append((i+start,'page',index+start))
    return out

def outline_entries(reader):
    def visit(nodes):
        for n in nodes:
            if isinstance(n,list):
                yield from visit(n)
            else:
                yield n
    return [(n.title,reader.get_destination_page_number(n)) for n in visit(reader.outline)]

def merge(folder,vol,studies):
    w=PdfWriter()
    cover=PdfReader(folder/('volume-'+vol+'.pdf'))
    if len(cover.pages)!=1:
        raise ValueError('Expected a one-page table of contents.')
    w.add_metadata({'/Title':TITLE+' / Volume '+vol+' / '+cover.metadata.title,
                    '/Author':AUTHOR,'/Subject':'Research report v1.0. Not externally peer reviewed.',
                    '/Keywords':'lonely runner, Diophantine approximation, arithmetic combinatorics'})
    w.append(cover,outline_item='Contents',import_outline=False)
    w.set_page_label(0,0,prefix='Contents')
    expected=[]
    outlines=[('Contents',0)]
    starts={}
    for code,key,title in studies:
        r=PdfReader(folder/(key+'.pdf'))
        start=len(w.pages)
        starts['go-'+code]=start
        expected.extend(links(r,start))
        entry=code+'  '+title
        outlines.append((entry,start))
        outlines.extend((text,idx+start) for text,idx in outline_entries(r))
        # Start with an uncached name tree when assigning the new prefix.
        r=PdfReader(folder/(key+'.pdf'))
        name_targets(r,code)
        w.append(r,outline_item=entry,import_outline=True)
        end=len(w.pages)-1
        w.set_page_label(start,end,style=PageLabelStyle.DECIMAL,prefix=code+'-',start=1)
        print(code,start+1,end+1,title)
    hit=set()
    for ref in w.pages[0]['/Annots']:
        action=ref.get_object()['/A']
        name=action['/D']
        if name in starts:
            target=starts[name]
            action[NameObject('/D')]=ArrayObject([w.pages[target].indirect_reference,NameObject('/Fit')])
            expected.append((0,'page',target))
            hit.add(name)
    if hit!=set(starts):
        raise ValueError(('Missing contents links',set(starts)-hit))
    w.page_mode='/UseOutlines'
    dest=folder/('Ren-Lonely-Runner-Volume-'+vol+'.pdf')
    w.write(dest)
    check=PdfReader(dest)
    actual=links(check)
    if Counter(actual)!=Counter(expected):
        raise ValueError(('Link verification failed',len(actual),len(expected),
                          list((Counter(expected)-Counter(actual)).items())[:5]))
    if outline_entries(check)!=outlines:
        raise ValueError(('Outline mismatch',len(outline_entries(check)),len(outlines)))
    for name,page in starts.items():
        assert check.page_labels[page]==name[3:]+'-1'
    print(dest.name,len(check.pages),'pages,',len(outlines),'bookmarks,',len(actual),'links verified')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,default=BASE/'build')
    ap.add_argument('--offline',action='store_true')
    ap.add_argument('--merge-only',action='store_true')
    ap.add_argument('--volumes-only',action='store_true')
    ap.add_argument('--jobs',type=int,default=2,choices=range(1,9))
    args=ap.parse_args()
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    if not args.merge_only:
        src=[BASE/('volume-'+i+'.tex') for i in ('I','II')]+[BASE/'papers'/(key+'.tex') for _,key,_ in CONTENTS]
        if not args.volumes_only:
            src.append(BASE/'report.tex')
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(lambda f:latex(f,out,args.offline),src))
    merge(out,'I',CONTENTS[:11])
    merge(out,'II',CONTENTS[11:])
