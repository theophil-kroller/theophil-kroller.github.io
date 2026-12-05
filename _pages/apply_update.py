"""Apply the role-card portfolio update to a local checkout, without committing or pushing."""
from pathlib import Path
import argparse, shutil
P=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('repository',type=Path,help='Path to local theophil-kroller.github.io checkout')
parser.add_argument('--check',action='store_true',help='Check the insertion point and assets without writing')
a=parser.parse_args(); root=a.repository.resolve(); target=root/'_pages'/'teaching.md'
if not target.is_file(): raise SystemExit(f'Not found: {target}')
source=target.read_text(encoding='utf-8'); anchor='<p>The figure below shows a clear support with 15 out of 17 students preferring the role-card format over the usual unstructured feedback format.</p>'
if '<!-- ROLE-CARDS-2026-COMPARISON:BEGIN -->' in source: raise SystemExit('Update is already present; no changes made.')
if source.count(anchor)!=1: raise SystemExit('Expected anchor is missing or not unique; no changes made. Please insert teaching_update.md manually directly before the original summer preference chart.')
block=(P/'teaching_update.md').read_text(encoding='utf-8'); new=source.replace(anchor,block+anchor,1)
assert new.replace(block,'',1)==source
assets=[p for p in (P/'assets').iterdir() if p.suffix in ('.png','.svg')]; assert len(assets)==8
out=root/'assets'/'img'/'role_cards_2026'
for p in assets:
 existing=out/p.name
 if existing.exists() and existing.read_bytes()!=p.read_bytes(): raise SystemExit(f'Asset conflict: {existing}; no changes made.')
if a.check: print('OK: insertion point unique, eight graphic assets available; no changes made.'); raise SystemExit(0)
out.mkdir(parents=True,exist_ok=True)
for p in assets: shutil.copy2(p,out/p.name)
target.write_text(new,encoding='utf-8')
print(f'Updated {target} and copied {len(assets)} images to {out}. Review with git diff; no commit or push performed.')
