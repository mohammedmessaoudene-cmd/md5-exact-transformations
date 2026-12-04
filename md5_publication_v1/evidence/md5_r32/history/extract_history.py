"""Extract only historical report text from refreshed, identified archives."""
from pathlib import Path
import hashlib,json,re,zipfile,shutil
ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
records=[]
for p in sorted((ROOT/'refreshed').glob('*.zip')):
    m=re.search(r'R(\d+)',p.name);campaign=int(m.group(1)) if m else p.stem
    destination=ROOT/(f'R{campaign}_from_archive' if m else p.stem);destination.mkdir(exist_ok=True)
    with zipfile.ZipFile(p) as z:
        members=[n for n in z.namelist() if Path(n).name.upper().startswith('RAPPORT') and n.lower().endswith(('.md','.txt'))]
        if not members:raise ValueError(f'No report in {p.name}')
        for k,name in enumerate(members):
            out=destination/(Path(name).name if len(members)==1 else f'{k}_'+Path(name).name)
            out.write_bytes(z.read(name))
            records.append({'campaign':campaign,'archive':str(p.relative_to(ROOT)),
              'archive_sha256':sha(p),'member':name,'report':str(out.relative_to(ROOT)),
              'report_sha256':sha(out),'report_bytes':out.stat().st_size,
              'code_reproduced_in_this_audit':False})
src=ROOT/'refreshed'/'RAPPORT_R15(1).md';dest=ROOT/'R15';dest.mkdir(exist_ok=True)
shutil.copy2(src,dest/'RAPPORT_R15.md')
records.append({'campaign':15,'report':'R15/RAPPORT_R15.md','report_sha256':sha(src),
  'source_title':'RAPPORT_R15(1).md','source_library_id':'libfile_38262a43e6188191a3c911cbfe01c3ab',
  'source_file_id':'file_00000000d9ac821084ae41d2630e66d2','code_reproduced_in_this_audit':False})
(ROOT/'ARCHIVE_PROVENANCE.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
