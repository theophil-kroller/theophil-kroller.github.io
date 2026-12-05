from pathlib import Path
import argparse, shutil, re
P=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('repository',type=Path);p.add_argument('--check',action='store_true');a=p.parse_args()
root=a.repository.resolve(); target=root/'_pages/teaching.md';s=target.read_text(encoding='utf-8');block=(P/'teaching_update.md').read_text(encoding='utf-8')
anchor='<p>The figure below shows a clear support with 15 out of 17 students preferring the role-card format over the usual unstructured feedback format.</p>'
start='<!-- ROLE-CARDS-2026-COMPARISON:BEGIN -->';end='<!-- ROLE-CARDS-2026-COMPARISON:END -->'
if start in s:
    if s.count(start)!=1 or s.count(end)!=1: raise SystemExit('Ambiguous existing update; no changes made.')
    stop=s.index(end)+len(end); tail=s[stop:]; old_heading='#### Original summer-term evaluation (June 2026)'
    if tail.lstrip().startswith(old_heading): tail=tail[tail.index(old_heading)+len(old_heading):].lstrip('\n')
    s=s[:s.index(start)]+block+tail.lstrip('\n')
else:
    if s.count(anchor)!=1: raise SystemExit('Original insertion anchor not unique; no changes made.')
    s=s.replace(anchor,block+anchor,1)
ca='| 11.11.2025 | Integrating AI into Teaching (Introduction) | Advanced | 6 |'
rows='| Ongoing | Body Language for Teaching (Körpersprache für die Lehre) | Advanced | 8 |\n| 14.10.2026 | Supervising Academic Work: Writing Didactics and Plagiarism Prevention (Wissenschaftliche Arbeiten betreuen: Schreibdidaktik und Plagiatsprävention) | Advanced | 5 |\n'
if rows not in s:
    if s.count(ca)!=1 or 'Körpersprache für die Lehre' in s or 'Schreibdidaktik und Plagiatsprävention' in s: raise SystemExit('Course table differs; review manually. No changes made.')
    s=s.replace(ca,rows+ca,1)
s=s.replace('Ongoing and planned entries refer to activities currently being completed as part of the TU Graz Teaching Academy Expert Module.','Ongoing and planned entries indicate activities not yet completed, including the Advanced course on body language and the Expert Module activities.',1)
assets=list((P/'assets').glob('*.png'))+list((P/'assets').glob('*.svg'))
assert len(assets)==14
if a.check: print('OK: role-card section and both course entries ready; no files written.');raise SystemExit(0)
dest=root/'assets/img/role_cards_2026';dest.mkdir(parents=True,exist_ok=True)
for f in assets:shutil.copy2(f,dest/f.name)
backup=target.with_suffix('.md.bak');
if not backup.exists():shutil.copy2(target,backup)
target.write_text(s,encoding='utf-8');print('Updated teaching.md and 14 figures. Review git diff; no commit or push performed.')
